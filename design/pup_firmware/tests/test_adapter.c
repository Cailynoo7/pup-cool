#include "adapter.h"
#include <assert.h>
#include <stdio.h>
typedef struct { Action log[4096];unsigned arg[4096],n;int fail; } Mock;
static Mock m;static Adapter a;static Inputs i;static uint64_t t;
static bool apply(void *ctx,Action op,unsigned arg) {
 Mock *p=ctx;assert(p->n<4096);p->log[p->n]=op;p->arg[p->n++]=arg;return (int)op!=p->fail;
}
static PowerEvidence evidence(bool ready,bool off) { return (PowerEvidence){true,ready,off,t,a.epoch}; }
static void tick(unsigned dt,bool ready,bool off) { t+=dt;adapter_step(&a,t,i,evidence(ready,off)); }
static void init(unsigned flags) {
 t=0;m=(Mock){.fail=-1};i=(Inputs){.uv_ok=true,.battery_valid=true,.battery_mv=3700};
 adapter_init(&a,t,flags,apply,&m);
 assert(m.n==3 && m.log[0]==RUN_LOW && m.log[1]==CLK_LOW && m.log[2]==PWM_SAFE);
 tick(1,false,true);assert(m.log[3]==SENSE_LOW && m.log[4]==IO_HIGH_Z);
 tick(20,false,true);
}
static void start(void) {
 init(RESET_POWER);i.button=true;tick(0,false,true);tick(20,false,true);
 tick(1500,false,true);assert(a.core.state==WAIT_POWER && a.run_applied);
}
static void startup_order(void) {
 start();unsigned n=0;
 for(unsigned k=0;k<m.n;k++)if(m.log[k]==CLK_PULSE){n++;assert(k>=2 && m.log[k-1]==RUN_HIGH && m.log[k-2]==PWM_SAFE);}
 assert(n==1);tick(1,true,false);assert(a.core.state==STARTUP);tick(299,true,false);
 for(unsigned k=0;k<m.n;k++)assert(m.log[k]!=PWM_MODULATE);
 tick(1,true,false);assert(a.core.state==RUNNING && m.log[m.n-1]==PWM_MODULATE && m.arg[m.n-1]==60);
}
static void evidence_contract(void) {
 start();i.power_ready=true; /* ignored, no valid evidence */
 adapter_step(&a,t,i,(PowerEvidence){0});assert(a.core.state==WAIT_POWER);
 PowerEvidence p=evidence(true,false);p.epoch--;adapter_step(&a,t,i,p);assert(a.core.state==WAIT_POWER);
 p=evidence(true,false);p.sampled_ms=t+1;adapter_step(&a,t,i,p);assert(a.core.state==WAIT_POWER);
 t+=30;p=evidence(true,false);p.sampled_ms=t-21;adapter_step(&a,t,i,p);assert(a.core.state==WAIT_POWER);
 p=evidence(true,true);adapter_step(&a,t,i,p);assert(a.core.state==WAIT_POWER);
 tick(1,true,false);assert(a.core.state==STARTUP);
 t+=21;p=evidence(true,false);p.sampled_ms=t-21;adapter_step(&a,t,i,p);assert(a.stopping && !a.core.out.run_allow);
}
static void shutdown_order(void) {
 start();tick(1,true,false);tick(300,true,false);unsigned k=m.n;
 i.usb=true;tick(0,true,false);assert(m.n==k+3);
 assert(m.log[k]==RUN_LOW && m.log[k+1]==CLK_LOW && m.log[k+2]==PWM_SAFE);
 tick(500,false,false);assert(m.n==k+3 && a.stopping);
 PowerEvidence p=evidence(false,true);p.epoch--;adapter_step(&a,t,i,p);assert(a.stopping);
 tick(1,false,true);assert(m.log[k+3]==SENSE_LOW && m.log[k+4]==IO_HIGH_Z);
 i.usb=false;tick(3000,false,true);assert(!a.core.out.run_allow); /* held key cannot rearm */
}
static void wake_reasons(void) {
 unsigned flags[]={0,RESET_POWER,RESET_BROWNOUT,RESET_WATCHDOG,RESET_SOFTWARE,RESET_UNKNOWN,WAKE_SHUTDOWN_BUTTON|RESET_BROWNOUT,128};
 for(unsigned k=0;k<sizeof flags/sizeof flags[0];k++) {
  t=0;m=(Mock){.fail=-1};i=(Inputs){.button=true,.uv_ok=true,.battery_valid=true,.battery_mv=3700};
  adapter_init(&a,0,flags[k],apply,&m);tick(1,false,true);tick(0,false,true);tick(20,false,true);tick(1500,false,true);assert(!a.core.out.run_allow);
 }
 t=0;m=(Mock){.fail=-1};adapter_init(&a,0,WAKE_SHUTDOWN_BUTTON,apply,&m);
 tick(1,false,true);tick(0,false,true);tick(20,false,true);tick(1500,false,true);assert(a.core.state==WAIT_POWER);
}
static void callback_failure(void) {
 start();m.fail=PWM_MODULATE;tick(1,true,false);tick(300,true,false);
 assert(a.io_failed && a.stopping && !a.core.out.run_allow);
 unsigned k=m.n;assert(m.log[k-3]==RUN_LOW && m.log[k-2]==CLK_LOW && m.log[k-1]==PWM_SAFE);
 m.fail=-1;tick(1,false,true);i.button=false;tick(20,false,true);i.button=true;tick(20,false,true);tick(2000,false,true);assert(!a.core.out.run_allow);
}
static void inhibit_same_start(void) {
 init(RESET_POWER);i.button=true;tick(0,false,true);tick(20,false,true);i.usb=true;tick(1500,false,true);
 for(unsigned k=0;k<m.n;k++)assert(m.log[k]!=CLK_PULSE);
}
static void no_ready_timeout(void) { start();tick(1000,false,false);assert(a.stopping && a.core.reason==POWER_TIMEOUT); }
static void stop_phase_transient(void) {
 t=0;m=(Mock){.fail=-1};i=(Inputs){.button=true,.usb=true,.uv_ok=true,.battery_valid=true,.battery_mv=3700};
 adapter_init(&a,0,WAKE_SHUTDOWN_BUTTON,apply,&m);
 tick(1,false,false);i.usb=false;tick(1,false,true);tick(1,false,true);
 tick(20,false,true);tick(1500,false,true);assert(!a.core.out.run_allow && !a.core.armed);
}
int main(void) {
 startup_order();evidence_contract();shutdown_order();wake_reasons();callback_failure();inhibit_same_start();no_ready_timeout();stop_phase_transient();
 puts("8 adapter test groups passed");return 0;
}
