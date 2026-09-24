#include "controller.h"
#include <string.h>
enum { DEBOUNCE_MS=20, LONG_MS=1500, QUALIFY_MS=400, STARTUP_MS=300,
       TIMEOUT_MS=1000, RESTART_MV=3500, STOP_MV=3300 };
static const unsigned duties[3]={40,65,100};
static bool active(State s) { return s==WAIT_POWER || s==STARTUP || s==RUNNING; }
static void stop(Controller *c, Reason why) {
    c->state=why==USER_STOP?OFF:LOCKOUT; c->reason=why;
    c->armed=false; c->consumed=true; c->low_active=false;
    memset(&c->out,0,sizeof c->out);
}
void controller_init(Controller *c,uint64_t now,bool wake_by_button) {
    memset(c,0,sizeof *c); c->state=OFF; c->last=now;
    c->raw_since=now; c->armed=wake_by_button;
}
void controller_step(Controller *c,uint64_t now,Inputs i) {
    bool down=false, up=false;
    c->out.clock_event=false;
    if(now<c->last) { stop(c,BAD_TIME); return; }
    c->last=now;
    if(i.button!=c->raw) { c->raw=i.button; c->raw_since=now; }
    if(c->stable!=c->raw && now-c->raw_since>=DEBOUNCE_MS) {
        c->stable=c->raw; down=c->stable; up=!c->stable;
        if(down) { c->pressed=now; c->consumed=false; }
    }
    /* Inhibits win over button edges and all timing transitions. */
    if(i.usb) { stop(c,USB_STOP); return; }
    if(i.hw_fault) { stop(c,HW_STOP); return; }
    if(active(c->state) && !i.uv_ok) { stop(c,HW_STOP); return; }
    if(active(c->state) && !i.battery_valid) { stop(c,SENSOR_INVALID); return; }
    if(!c->raw && !c->stable && now-c->raw_since>=DEBOUNCE_MS) c->armed=true;
    if(down && c->armed && (c->state==OFF || c->state==LOCKOUT)) {
        c->state=QUALIFY; c->phase=now; c->reason=NONE;
        c->out.sense_enable=true;
    }
    if(c->state==QUALIFY) {
        if(!c->stable) { c->state=OFF; c->out.sense_enable=false; return; }
        if(now-c->pressed>=LONG_MS && now-c->phase>=QUALIFY_MS) {
            c->consumed=true;
            if(!i.battery_valid) { stop(c,SENSOR_INVALID); return; }
            if(i.battery_mv<RESTART_MV || !i.uv_ok) { stop(c,UV_STOP); return; }
            c->state=WAIT_POWER; c->phase=now; c->speed=0;
            c->out.run_allow=true; c->out.clock_event=true;
            c->out.fan_duty=100;
        }
        return;
    }
    if(active(c->state) && c->stable && !c->consumed && now-c->pressed>=LONG_MS) {
        stop(c,USER_STOP); return;
    }
    if(active(c->state)) {
        if(i.battery_mv<STOP_MV) {
            if(!c->low_active) { c->low_active=true; c->low_since=now; }
            if(now-c->low_since>=TIMEOUT_MS) { stop(c,UV_STOP); return; }
        } else c->low_active=false;
    }
    if(c->state==WAIT_POWER) {
        /* Late readiness does not hide a timeout. */
        if(now-c->phase>=TIMEOUT_MS) { stop(c,POWER_TIMEOUT); return; }
        if(i.power_ready) { c->state=STARTUP; c->phase=now; }
    } else if(c->state==STARTUP) {
        if(!i.power_ready) { stop(c,HW_STOP); return; }
        if(now-c->phase>=STARTUP_MS) {
            c->state=RUNNING; c->fg_last=now;
            c->out.fan_duty=duties[c->speed];
        }
    } else if(c->state==RUNNING) {
        if(!i.power_ready) { stop(c,HW_STOP); return; }
        if(i.fg_edge) c->fg_last=now;
        if(now-c->fg_last>=TIMEOUT_MS) { stop(c,FG_STOP); return; }
        if(up && !c->consumed) {
            c->speed=(c->speed+1)%3; c->out.fan_duty=duties[c->speed];
        }
    }
}
