#include "adapter.h"
#include <string.h>
enum { EVIDENCE_MAX_AGE_MS=20 };
static bool emit(Adapter *a,Action op,unsigned v) {
    if(!a->apply || !a->apply(a->context,op,v)) { a->io_failed=true; return false; }
    return true;
}
static void begin_stop(Adapter *a,uint64_t now) {
    a->epoch++; a->stop_ms=now; a->stopping=true; a->stopped=false;
    a->run_applied=false;
    /* Do not short-circuit: attempt all three immediate safe actions. */
    emit(a,RUN_LOW,0);emit(a,CLK_LOW,0);emit(a,PWM_SAFE,0);
}
static bool fresh(Adapter *a,uint64_t now,PowerEvidence p,uint64_t since) {
    return p.valid && !(p.ready && p.off) && p.epoch==a->epoch &&
        p.sampled_ms>=since && p.sampled_ms<=now && now-p.sampled_ms<=EVIDENCE_MAX_AGE_MS;
}
void adapter_init(Adapter *a,uint64_t now,unsigned flags,Apply apply,void *ctx) {
    memset(a,0,sizeof *a);a->apply=apply;a->context=ctx;a->last_ms=now;
    controller_init(&a->core,now,flags==WAKE_SHUTDOWN_BUTTON);
    begin_stop(a,now);
}
void adapter_step(Adapter *a,uint64_t now,Inputs i,PowerEvidence p) {
    if(now<a->last_ms) {
        controller_step(&a->core,now,i);a->io_failed=true;begin_stop(a,a->last_ms);return;
    }
    a->last_ms=now;
    if(a->stopping) {
        a->pending_usb |= i.usb; a->pending_fault |= i.hw_fault;
        if(fresh(a,now,p,a->stop_ms) && p.off) {
            bool ok=emit(a,SENSE_LOW,0);
            if(ok) ok=emit(a,IO_HIGH_Z,0);
            if(ok) { a->stopping=false;a->stopped=true;a->sense_applied=false; }
        }
        return; /* no startup in the same call as shutdown completion */
    }
    i.usb |= a->pending_usb; i.hw_fault |= a->pending_fault;
    a->pending_usb=false; a->pending_fault=false;
    i.power_ready=a->run_applied && fresh(a,now,p,a->start_ms) && p.ready;
    if(a->io_failed) i.hw_fault=true;
    controller_step(&a->core,now,i);
    if(a->io_failed) return; /* callback fault requires adapter reinitialization */
    if(!a->core.out.sense_enable) {
        if(!a->stopped) begin_stop(a,now);
        return;
    }
    if(!a->sense_applied) {
        a->stopped=false;
        if(!emit(a,IO_ACTIVE,0) || !emit(a,CLK_LOW,0) || !emit(a,PWM_SAFE,0) || !emit(a,SENSE_HIGH,0)) goto failure;
        a->sense_applied=true;
    }
    if(a->core.out.clock_event) {
        if(a->run_applied) goto failure;
        if(!emit(a,PWM_SAFE,0) || !emit(a,RUN_HIGH,0) || !emit(a,CLK_PULSE,0)) goto failure;
        a->epoch++;a->start_ms=now;a->run_applied=true;
    }
    if(a->run_applied && a->core.out.run_allow) {
        if(a->core.out.fan_duty==100) {
            if(!emit(a,PWM_SAFE,0)) goto failure;
        } else if(!emit(a,PWM_MODULATE,100-a->core.out.fan_duty)) goto failure;
    }
    return;
failure:
    a->io_failed=true;i.hw_fault=true;controller_step(&a->core,now,i);begin_stop(a,now);
}
