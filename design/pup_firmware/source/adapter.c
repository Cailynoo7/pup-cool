#include "adapter.h"
#include <string.h>
static bool emit(Adapter *a,Action op) {
    uint64_t done=UINT64_MAX;
    ApplyResult result=a->apply?a->apply(a->context,op,&done):APPLY_ERROR;
    a->veto_reason=NONE;
    bool timestamp=done!=UINT64_MAX && done>=a->last_us && done>=a->action_done_us &&
        done-a->last_us<=PUP_CALLBACK_BUDGET_US;
    if(timestamp) a->action_done_us=done;
    if(timestamp && op==CLK_HIGH && (result==APPLY_USB_VETO || result==APPLY_FAULT_VETO)) {
        a->veto_reason=result==APPLY_USB_VETO?USB_STOP:HW_STOP;return false;
    }
    if(result!=APPLY_OK || !timestamp) { a->io_failed=true;return false; }
    return true;
}
static void begin_stop(Adapter *a) {
    a->run_applied=false;
    /* Both attempted even when the first fails. Keep SENSE alive on failure. */
    bool run_ok=emit(a,RUN_LOW);
    bool clock_ok=emit(a,CLK_LOW);
    a->phase_us=a->action_done_us;
    a->phase=run_ok && clock_ok?STOP_HOLD:STOP_FAILED;
    if(a->io_failed) controller_abort(&a->core,IO_FAILURE);
}
static void failure(Adapter *a,Reason why) {
    a->io_failed=true; controller_abort(&a->core,why); begin_stop(a);
    controller_abort(&a->core,why);
}
static bool fresh(const Adapter *a,uint64_t now,SenseSample p) {
    return a->sense_applied && p.epoch==a->epoch && p.sampled_us<=now &&
        p.sampled_us>=a->sense_us && p.sampled_us-a->sense_us>=PUP_ADC_SETTLE_US &&
        now-p.sampled_us<=PUP_SAMPLE_MAX_AGE_US;
}
void adapter_init(Adapter *a,uint64_t now,unsigned flags,Apply apply,void *ctx) {
    memset(a,0,sizeof *a);a->apply=apply;a->context=ctx;a->last_us=now;a->action_done_us=now;
    controller_init(&a->core,now,flags==WAKE_SHUTDOWN_BUTTON);begin_stop(a);
}
void adapter_step(Adapter *a,uint64_t now,BoardInputs i,SenseSample p) {
    if(now<a->last_us || now<a->action_done_us) { failure(a,BAD_TIME); return; }
    uint64_t gap=now-a->last_us;a->last_us=now;
    a->pending_usb|=i.usb_trip;a->pending_fault|=i.fault_trip;
    if(a->phase==STOP_FAILED) return;
    if(a->phase==STOP_HOLD) {
        if(now-a->phase_us>=PUP_STOP_CLEAR_HOLD_US) {
            if(!emit(a,SENSE_LOW)) { a->phase=STOP_FAILED;controller_abort(&a->core,IO_FAILURE);return; }
            a->sense_applied=false;
            if(!emit(a,IO_HIGH_Z)) { a->phase=STOP_FAILED;controller_abort(&a->core,IO_FAILURE);return; }
            a->phase=QUIET;
        }
        return; /* never arm in the call that completes shutdown */
    }
    if(a->io_failed) return; /* external explicit reinitialization required */
    if(a->phase!=QUIET && gap>PUP_SERVICE_MAX_GAP_US) { failure(a,SERVICE_GAP);return; }
    bool valid=fresh(a,now,p);
    Inputs in={.button=i.button,.usb=a->pending_usb || (valid && p.status_valid && p.usb_present),
        .hw_fault=a->pending_fault || (valid && p.status_valid && p.boost_fault),
        .sense_ready=valid && p.status_valid,.battery_valid=valid && p.battery_valid,
        .battery_mv=p.battery_mv,.clocked=a->phase==ON && a->run_applied,
        .clocked_at_us=a->clock_rise_us,.fg_edge=valid && p.fg_valid,
        .fg_at_us=p.fg_at_us};
    a->pending_usb=false;a->pending_fault=false;
    controller_step(&a->core,now,in);
    if(!a->core.out.sense_enable) {
        if(a->phase!=QUIET) begin_stop(a);
        return;
    }
    if(a->phase==QUIET) {
        if(a->epoch==UINT64_MAX) { failure(a,IO_FAILURE);return; }
        if(!emit(a,RUN_LOW) || !emit(a,CLK_LOW) || !emit(a,IO_ACTIVE) || !emit(a,SENSE_HIGH)) goto fail;
        a->epoch++;a->sense_us=a->action_done_us;a->sense_applied=true;a->run_applied=false;a->phase=SENSING;
        return;
    }
    if(!a->core.out.run_allow) return;
    switch(a->phase) {
    case SENSING:
        if(!emit(a,RUN_HIGH)) goto fail;
        a->phase=RUN_SETUP;a->phase_us=a->action_done_us;break;
    case RUN_SETUP:
        if(now-a->phase_us>=PUP_RUN_SETUP_US) {
            if(!emit(a,CLK_HIGH)) goto fail;
            a->clock_rise_us=a->action_done_us;a->phase=CLOCK_HIGH;a->phase_us=a->action_done_us;
        }
        break;
    case CLOCK_HIGH:
        if(now-a->phase_us>PUP_CLOCK_HIGH_MAX_US) { failure(a,SERVICE_GAP);return; }
        if(now-a->phase_us>=PUP_CLOCK_HIGH_MIN_US) {
            if(!emit(a,CLK_LOW)) goto fail;
            if(a->action_done_us-a->phase_us>PUP_CLOCK_HIGH_MAX_US) { failure(a,SERVICE_GAP);return; }
            a->phase=CLOCK_LOW_HOLD;a->phase_us=a->action_done_us;
        }
        break;
    case CLOCK_LOW_HOLD:
        if(now-a->phase_us>=PUP_CLOCK_LOW_HOLD_US) { a->run_applied=true;a->phase=ON; }
        break;
    default:break;
    }
    return;
fail:
    if(a->veto_reason!=NONE) { controller_abort(&a->core,a->veto_reason);begin_stop(a); }
    else failure(a,IO_FAILURE);
}
bool adapter_can_sleep(const Adapter *a) {
    return a->core.last_us==a->last_us && a->phase==QUIET && !a->io_failed && !a->pending_usb && !a->pending_fault &&
        !a->core.out.run_allow && !a->core.out.sense_enable &&
        (a->core.state==OFF || a->core.state==LOCKOUT) &&
        !a->core.raw && !a->core.stable &&
        a->core.last_us-a->core.raw_since_us>=PUP_DEBOUNCE_US;
}
