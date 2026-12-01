#include "controller.h"
#include <string.h>
static bool powered(State s) { return s==ARMING || s==STARTUP || s==RUNNING; }
void controller_abort(Controller *c,Reason why) {
    c->state=why==USER_STOP?OFF:LOCKOUT; c->reason=why;
    c->armed=false; c->consumed=true; c->qualifying=false; c->low_active=false;
    memset(&c->out,0,sizeof c->out);
}
void controller_init(Controller *c,uint64_t now,bool wake_by_button) {
    memset(c,0,sizeof *c); c->state=OFF; c->last_us=now;
    c->raw_since_us=now; c->armed=wake_by_button;
}
void controller_step(Controller *c,uint64_t now,Inputs i) {
    bool down=false;
    if(now<c->last_us) { controller_abort(c,BAD_TIME); return; }
    uint64_t gap=now-c->last_us; c->last_us=now;
    if(i.button!=c->raw) { c->raw=i.button; c->raw_since_us=now; }
    if(c->stable!=c->raw && now-c->raw_since_us>=PUP_DEBOUNCE_US) {
        c->stable=c->raw; down=c->stable;
        if(down) { c->pressed_us=now; c->consumed=false; }
    }
    /* Vetoes win over clock acknowledgements, FG, button and timeout edges. */
    if(i.usb) { controller_abort(c,USB_STOP); return; }
    if(i.hw_fault) { controller_abort(c,HW_STOP); return; }
    if((c->state==QUALIFY || powered(c->state)) && gap>PUP_SERVICE_MAX_GAP_US) {
        controller_abort(c,SERVICE_GAP); return;
    }
    if(!c->raw && !c->stable && now-c->raw_since_us>=PUP_DEBOUNCE_US) c->armed=true;
    if(down && c->armed && (c->state==OFF || c->state==LOCKOUT)) {
        c->state=QUALIFY; c->phase_us=now; c->reason=NONE;
        c->qualifying=false; c->armed=false; c->out.sense_enable=true;
    }
    if(c->state==QUALIFY) {
        /* Raw release vetoes startup even inside release debounce. */
        if(!c->raw) { c->state=OFF; c->qualifying=false; c->out.sense_enable=false; return; }
        bool eligible=i.sense_ready && i.battery_valid && i.battery_mv>=PUP_RESTART_MV;
        if(!eligible) c->qualifying=false;
        else if(!c->qualifying) { c->qualifying=true; c->qualified_since_us=now; }
        if(now-c->pressed_us>=PUP_LONG_US) {
            c->consumed=true;
            if(!i.sense_ready || !i.battery_valid) { controller_abort(c,SENSOR_INVALID); return; }
            if(i.battery_mv<PUP_RESTART_MV) { controller_abort(c,UV_STOP); return; }
            if(!c->qualifying || now-c->qualified_since_us<PUP_QUALIFY_US) {
                controller_abort(c,NOT_QUALIFIED); return;
            }
            c->state=ARMING; c->phase_us=now; c->out.run_allow=true;
        }
        return;
    }
    if(!powered(c->state)) return;
    if(!i.sense_ready || !i.battery_valid) { controller_abort(c,SENSOR_INVALID); return; }
    if(c->raw && c->stable && !c->consumed && now-c->pressed_us>=PUP_LONG_US) {
        controller_abort(c,USER_STOP); return;
    }
    if(i.battery_mv<PUP_STOP_MV) {
        if(!c->low_active) { c->low_active=true; c->low_since_us=now; }
        if(now-c->low_since_us>=PUP_UV_DELAY_US) { controller_abort(c,UV_STOP); return; }
    } else c->low_active=false;
    if(c->state==ARMING) {
        if(now-c->phase_us>=PUP_ARM_TIMEOUT_US) { controller_abort(c,ARM_TIMEOUT); return; }
        if(!i.clocked) return;
        if(i.clocked_at_us<c->phase_us || i.clocked_at_us>now) {
            controller_abort(c,BAD_START_EVIDENCE); return;
        }
        c->state=STARTUP; c->phase_us=i.clocked_at_us;
    } else if(!i.clocked || i.clocked_at_us!=c->phase_us) {
        controller_abort(c,BAD_START_EVIDENCE); return;
    }
    if(c->state==STARTUP && now-c->phase_us>=PUP_FG_MASK_US) {
        c->state=RUNNING; c->fg_last_us=c->phase_us+PUP_FG_MASK_US;
    }
    if(c->state==RUNNING) {
        if(i.fg_edge && i.fg_at_us>=c->phase_us+PUP_FG_MASK_US &&
           i.fg_at_us>c->fg_last_us && i.fg_at_us<=now) {
            if(i.fg_at_us-c->fg_last_us>=PUP_FG_LOSS_US) { controller_abort(c,FG_STOP);return; }
            c->fg_last_us=i.fg_at_us;
        }
        if(now-c->fg_last_us>=PUP_FG_LOSS_US) controller_abort(c,FG_STOP);
    }
}
