#include "adapter.h"
#include <assert.h>
#include <stdio.h>
typedef struct { Action op;uint64_t us; } Entry;
typedef struct { Entry log[10000];unsigned n;int fail;uint64_t delay[8];bool veto_clock,clk;unsigned bad_stamp;ApplyResult veto_kind; } Mock;
static Mock m;static Adapter a;static BoardInputs i;static uint64_t t;static bool auto_fg;static unsigned battery_mv=3700;static unsigned tests;
static ApplyResult apply(void *ctx,Action op,uint64_t *done) {
    Mock *p=ctx;assert(p->n<10000);p->log[p->n++]=(Entry){op,t};
    t+=p->delay[op];*done=t;
    if(op==CLK_HIGH && p->bad_stamp==1)*done=UINT64_MAX;
    if(op==CLK_HIGH && p->bad_stamp==2)*done=t-1;
    if(op==CLK_HIGH && p->bad_stamp==3)*done=t+PUP_CALLBACK_BUDGET_US+1;
    if(op==CLK_HIGH && p->veto_clock)return p->veto_kind?p->veto_kind:APPLY_USB_VETO;
    if(op==CLK_HIGH)p->clk=true;
    if(op==CLK_LOW)p->clk=false;
    return (int)op==p->fail?APPLY_ERROR:APPLY_OK;
}
static SenseSample sample(void) {
    return (SenseSample){.status_valid=true,.battery_valid=true,.battery_mv=battery_mv,
        .sampled_us=t,.epoch=a.epoch,.fg_valid=auto_fg,.fg_at_us=t};
}
static void tick(uint64_t dt) { t+=dt;adapter_step(&a,t,i,sample()); }
static void advance(uint64_t dt) { uint64_t end=t+dt;while(t<end)tick(end-t>1000?1000:end-t); }
static unsigned count(Action op) { unsigned n=0;for(unsigned k=0;k<m.n;k++)n+=m.log[k].op==op;return n; }
static void boot(unsigned flags,bool held,int fail) {
    t=0;m=(Mock){.fail=fail};i=(BoardInputs){.button=held};auto_fg=false;battery_mv=3700;
    adapter_init(&a,t,flags,apply,&m);
}
static void init(void) {
    boot(RESET_POWER,false,-1);assert(m.n==2 && m.log[0].op==RUN_LOW && m.log[1].op==CLK_LOW);
    tick(PUP_STOP_CLEAR_HOLD_US-1);assert(m.n==2);tick(1);
    assert(m.n==4 && m.log[2].op==SENSE_LOW && m.log[3].op==IO_HIGH_Z);
    assert(!adapter_can_sleep(&a));advance(PUP_DEBOUNCE_US);assert(adapter_can_sleep(&a));
}
static void press(void) { i.button=true;tick(0);advance(PUP_DEBOUNCE_US); }
static void release(void) { i.button=false;tick(0);advance(PUP_DEBOUNCE_US); }
static void setup(void) {
    init();press();assert(a.phase==SENSING);advance(PUP_LONG_US);
    assert(a.core.state==ARMING && a.phase==RUN_SETUP && count(CLK_HIGH)==0);
}
static void pulse(void) {
    tick(PUP_RUN_SETUP_US);assert(a.phase==CLOCK_HIGH);
    tick(PUP_CLOCK_HIGH_MIN_US);assert(a.phase==CLOCK_LOW_HOLD);
    tick(PUP_CLOCK_LOW_HOLD_US);assert(a.phase==ON);tick(0);assert(a.core.state==STARTUP);
}
static void running(void) {
    setup();pulse();advance(a.clock_rise_us+PUP_FG_MASK_US-t);assert(a.core.state==RUNNING);release();auto_fg=true;
}
#define TEST(f) do{f();++tests;puts("PASS " #f);}while(0)
static void exact_gpio_order(void) {
    setup();unsigned k=m.n;assert(m.log[k-1].op==RUN_HIGH);
    unsigned sense=0;
    for(unsigned n=0;n<m.n;n++)if(m.log[n].op==SENSE_HIGH)sense=n;
    assert(sense>=3 && m.log[sense-1].op==IO_ACTIVE && m.log[sense-2].op==CLK_LOW && m.log[sense-3].op==RUN_LOW);
    tick(PUP_RUN_SETUP_US-1);assert(m.n==k);tick(1);assert(m.log[k].op==CLK_HIGH);
    assert(m.log[k].us-m.log[k-1].us==PUP_RUN_SETUP_US);
    tick(PUP_CLOCK_HIGH_MIN_US-1);assert(m.n==k+1);tick(1);assert(m.log[k+1].op==CLK_LOW);
    tick(PUP_CLOCK_LOW_HOLD_US-1);assert(a.phase==CLOCK_LOW_HOLD);tick(1);assert(a.phase==ON);
    tick(0);assert(a.core.state==STARTUP && a.core.phase_us==m.log[k].us);
    assert(count(CLK_HIGH)==1);
}
static void fullspeed_no_short_press_reclock(void) {
    running();for(unsigned n=0;n<10;n++) { press();release();assert(a.phase==ON && a.core.out.run_allow); }
    assert(count(CLK_HIGH)==1 && count(RUN_HIGH)==1);
}
static void stale_future_epoch_and_settle(void) {
    for(unsigned mode=0;mode<6;mode++) {
        setup();SenseSample p=sample();
        switch(mode) {
        case 0:p.epoch--;break;
        case 1:p.sampled_us=t+1;break;
        case 2:p.sampled_us=t-PUP_SAMPLE_MAX_AGE_US-1;break;
        case 3:p.sampled_us=a.sense_us+PUP_ADC_SETTLE_US-1;break;
        case 4:p.status_valid=false;break;
        default:p.battery_valid=false;break;
        }
        adapter_step(&a,t,i,p);assert(a.phase==STOP_HOLD && count(CLK_HIGH)==0);
        assert(a.core.reason==SENSOR_INVALID);
    }
    setup();SenseSample p=sample();p.sampled_us=t-PUP_SAMPLE_MAX_AGE_US;
    adapter_step(&a,t,i,p);assert(a.phase==RUN_SETUP); /* inclusive age boundary */
}
static void qualify_from_actual_samples(void) {
    init();press();advance(PUP_LONG_US-100000);
    SenseSample p=sample();p.battery_mv=3499;adapter_step(&a,t,i,p);
    tick(1);advance(99999);assert(a.core.reason==NOT_QUALIFIED && count(CLK_HIGH)==0);
    /* Power-domain readings must wait for a new epoch after a fresh restart. */
    tick(PUP_STOP_CLEAR_HOLD_US);release();press();SenseSample old=sample();old.epoch--;
    uint64_t end=t+PUP_LONG_US;
    while(t<end) { t+=1000;old.sampled_us=t;adapter_step(&a,t,i,old); }
    assert(a.core.reason==SENSOR_INVALID && count(CLK_HIGH)==0);
}
static void veto_each_clock_phase(void) {
    for(unsigned phase=0;phase<4;phase++)for(unsigned fault=0;fault<2;fault++) {
        setup();if(phase>=1)tick(PUP_RUN_SETUP_US);if(phase>=2)tick(PUP_CLOCK_HIGH_MIN_US);
        if(phase>=3){tick(PUP_CLOCK_LOW_HOLD_US);tick(0);}
        unsigned high=count(CLK_HIGH),n=m.n;i.usb_trip=!fault;i.fault_trip=fault;tick(0);
        assert(m.n==n+2 && m.log[n].op==RUN_LOW && m.log[n+1].op==CLK_LOW);
        assert(a.phase==STOP_HOLD && !a.core.out.run_allow && count(CLK_HIGH)==high);
        i.usb_trip=false;i.fault_trip=false;tick(PUP_STOP_CLEAR_HOLD_US);advance(2000000);
        assert(count(CLK_HIGH)==high && !a.core.out.run_allow);
    }
    setup();SenseSample p=sample();p.boost_fault=true;adapter_step(&a,t,i,p);assert(count(CLK_HIGH)==0);
    setup();tick(PUP_RUN_SETUP_US-1);i.usb_trip=true;tick(1);assert(count(CLK_HIGH)==0);
}
static void stop_guard_and_no_discharge_dependency(void) {
    running();unsigned n=m.n;i.usb_trip=true;tick(0);i.usb_trip=false;
    assert(m.log[n].op==RUN_LOW && m.log[n+1].op==CLK_LOW);uint64_t stop=t;
    tick(PUP_STOP_CLEAR_HOLD_US-1);assert(m.n==n+2);
    tick(1);assert(m.log[n+2].op==SENSE_LOW && m.log[n+3].op==IO_HIGH_Z);
    assert(m.log[n+2].us-stop==PUP_STOP_CLEAR_HOLD_US && !a.sense_applied);
    assert(!adapter_can_sleep(&a));tick(0);assert(adapter_can_sleep(&a));
    /* Old powered samples cannot be reused to start, and held key cannot rearm. */
    i.button=true;tick(0);advance(PUP_DEBOUNCE_US+PUP_LONG_US); /* new press is allowed after prior release */
    assert(a.phase==RUN_SETUP || a.phase==CLOCK_HIGH || a.phase==ON || a.phase==CLOCK_LOW_HOLD);
}
static void held_key_no_restart_and_sleep(void) {
    setup();pulse();i.usb_trip=true;tick(0);i.usb_trip=false;
    tick(PUP_STOP_CLEAR_HOLD_US);advance(2000000);assert(count(CLK_HIGH)==1 && !adapter_can_sleep(&a));
    release();assert(adapter_can_sleep(&a));press();advance(PUP_LONG_US);assert(a.phase==RUN_SETUP);
    init();i.button=true;i.usb_trip=true;tick(0);assert(!adapter_can_sleep(&a)); /* raw hold wins sleep even on veto */
}
static void events_during_stop_and_wake_flags(void) {
    unsigned flags[]={0,RESET_POWER,RESET_BROWNOUT,RESET_WATCHDOG,RESET_SOFTWARE,RESET_UNKNOWN,
        WAKE_SHUTDOWN_BUTTON|RESET_BROWNOUT,128};
    for(unsigned k=0;k<sizeof flags/sizeof flags[0];k++) {
        boot(flags[k],true,-1);advance(2000000);assert(count(CLK_HIGH)==0 && !a.core.out.run_allow);
    }
    boot(WAKE_SHUTDOWN_BUTTON,true,-1);advance(2000000);assert(count(CLK_HIGH)==1 && a.core.state==STARTUP);
    boot(WAKE_SHUTDOWN_BUTTON,true,-1);i.usb_trip=true;tick(1);i.usb_trip=false;
    advance(2000000);assert(count(CLK_HIGH)==0 && !a.core.out.run_allow);
    boot(WAKE_SHUTDOWN_BUTTON,true,-1);i.fault_trip=true;tick(1);i.fault_trip=false;
    advance(2000000);assert(count(CLK_HIGH)==0);
}
static void every_callback_failure(void) {
    for(unsigned op=RUN_LOW;op<=CLK_HIGH;op++) {
        init();
        if(op==IO_ACTIVE || op==SENSE_HIGH) { m.fail=(int)op;press(); }
        else if(op==RUN_HIGH) { press();m.fail=(int)op;advance(PUP_LONG_US); }
        else {
            setup();
            if(op==CLK_HIGH) { m.fail=(int)op;tick(PUP_RUN_SETUP_US); }
            else if(op==CLK_LOW) { tick(PUP_RUN_SETUP_US);m.fail=(int)op;tick(PUP_CLOCK_HIGH_MIN_US); }
            else {
                pulse();m.fail=(int)op;i.usb_trip=true;tick(0);i.usb_trip=false;
                if(op==SENSE_LOW || op==IO_HIGH_Z)tick(PUP_STOP_CLEAR_HOLD_US);
            }
        }
        assert(a.io_failed && !a.core.out.run_allow && !adapter_can_sleep(&a));
        unsigned highs=count(CLK_HIGH);m.fail=-1;advance(3000000);release();press();advance(2000000);
        assert(count(CLK_HIGH)==highs && !a.core.out.run_allow);
    }
    boot(RESET_POWER,false,RUN_LOW);
    assert(m.n==2 && m.log[0].op==RUN_LOW && m.log[1].op==CLK_LOW && a.phase==STOP_FAILED);
    m.fail=-1;advance(10000);assert(count(SENSE_LOW)==0); /* keep domain on if clear not executed */
}
static void clock_high_and_scheduler_bounds(void) {
    setup();tick(PUP_RUN_SETUP_US);tick(PUP_CLOCK_HIGH_MAX_US);assert(a.phase==CLOCK_LOW_HOLD);
    setup();tick(PUP_RUN_SETUP_US);tick(PUP_CLOCK_HIGH_MAX_US+1);assert(a.io_failed && a.core.reason==SERVICE_GAP);
    setup();tick(PUP_SERVICE_MAX_GAP_US+1);assert(a.io_failed && count(CLK_HIGH)==0);
    setup();t--;adapter_step(&a,t,i,sample());assert(a.io_failed && a.core.reason==BAD_TIME);
}
static void fg_epoch_and_original_event_time(void) {
    running();auto_fg=false;SenseSample p=sample();p.fg_valid=true;p.fg_at_us=t;
    uint64_t edge=t;adapter_step(&a,t,i,p);
    for(unsigned n=0;n<999;n++) {t+=1000;p.sampled_us=t;adapter_step(&a,t,i,p);}
    assert(a.core.out.run_allow);t=edge+PUP_FG_LOSS_US;p.sampled_us=t;adapter_step(&a,t,i,p);
    assert(a.core.reason==FG_STOP && a.phase==STOP_HOLD);
    setup();pulse();uint64_t start=a.clock_rise_us;
    uint64_t end=start+PUP_FG_MASK_US+PUP_FG_LOSS_US;
    while(t<end) { t+=end-t>1000?1000:end-t;p=sample();p.fg_valid=true;p.fg_at_us=start-1;adapter_step(&a,t,i,p); }
    assert(a.core.reason==FG_STOP); /* pre-start FG cannot extend observation */
}
static void gpio_completion_guards(void) {
    init();press();m.delay[RUN_HIGH]=7;advance(PUP_LONG_US);
    assert(a.phase_us==t && a.phase==RUN_SETUP);
    unsigned n=m.n;m.delay[CLK_HIGH]=11;
    tick(PUP_RUN_SETUP_US-1);assert(m.n==n);tick(1);
    assert(a.phase_us==t && a.phase==CLOCK_HIGH);
    m.delay[CLK_LOW]=13;tick(PUP_CLOCK_HIGH_MIN_US-1);assert(m.n==n+1);
    tick(1);assert(a.phase_us==t && a.phase==CLOCK_LOW_HOLD);
    tick(PUP_CLOCK_LOW_HOLD_US);tick(0);
    m.delay[RUN_LOW]=17;i.usb_trip=true;tick(0);i.usb_trip=false;
    assert(a.phase_us==t && a.phase==STOP_HOLD);n=m.n;
    tick(PUP_STOP_CLEAR_HOLD_US-1);assert(m.n==n);tick(1);assert(a.phase==QUIET);
    setup();m.veto_clock=true;tick(PUP_RUN_SETUP_US);
    assert(!a.io_failed && a.core.reason==USB_STOP && !m.clk && !a.core.out.run_allow);
    setup();m.delay[CLK_HIGH]=PUP_CALLBACK_BUDGET_US+1;tick(PUP_RUN_SETUP_US);
    assert(a.io_failed && !a.core.out.run_allow);
}
static void missing_or_bad_completion_timestamp(void) {
    for(unsigned mode=1;mode<=3;mode++) {
        setup();m.bad_stamp=mode;tick(PUP_RUN_SETUP_US);
        assert(a.io_failed && a.core.reason==IO_FAILURE && !a.core.out.run_allow && !m.clk);
    }
    t=0;i=(BoardInputs){0};adapter_init(&a,0,RESET_POWER,NULL,NULL);
    assert(a.io_failed && a.phase==STOP_FAILED);
    setup();tick(PUP_RUN_SETUP_US);m.delay[CLK_LOW]=1;
    tick(PUP_CLOCK_HIGH_MAX_US);assert(a.io_failed && a.core.reason==SERVICE_GAP && !m.clk);
}
static void clock_veto_manual_recovery(void) {
 for(unsigned kind=APPLY_USB_VETO;kind<=APPLY_FAULT_VETO;kind++) {
  setup();m.veto_clock=true;m.veto_kind=(ApplyResult)kind;tick(PUP_RUN_SETUP_US);
  assert(!a.io_failed && a.phase==STOP_HOLD && !a.core.out.run_allow);
  assert(a.core.reason==(kind==APPLY_USB_VETO?USB_STOP:HW_STOP));
  m.veto_clock=false;advance(2000000);assert(count(CLK_HIGH)==1 && !a.core.out.run_allow);
  release();press();advance(PUP_LONG_US);assert(a.phase==RUN_SETUP);pulse();assert(a.phase==ON);
 }
}
static void uv_then_button_recovery(void) {
 running();battery_mv=3299;tick(0);advance(PUP_UV_DELAY_US);
 assert(a.core.reason==UV_STOP && !a.io_failed);battery_mv=3700;
 advance(2000000);assert(!a.core.out.run_allow && count(CLK_HIGH)==1);
 release();press();advance(PUP_LONG_US);assert(a.phase==RUN_SETUP);pulse();
 assert(a.phase==ON && count(CLK_HIGH)==2);
}
static void continuing_inhibit_blocks_rearm(void) {
 setup();m.veto_clock=true;tick(PUP_RUN_SETUP_US);m.veto_clock=false;
 advance(PUP_STOP_CLEAR_HOLD_US);release();press();advance(PUP_ADC_SETTLE_US);
 SenseSample p=sample();p.usb_present=true;adapter_step(&a,t,i,p);
 assert(a.core.reason==USB_STOP && !a.io_failed && !a.core.out.run_allow);
 assert(count(CLK_HIGH)==1);
 advance(2000000);assert(!a.core.out.run_allow);
 release();press();advance(PUP_LONG_US);pulse();assert(a.phase==ON);
 running();battery_mv=3299;tick(0);advance(PUP_UV_DELAY_US);
 release();press();advance(PUP_LONG_US);assert(!a.core.out.run_allow && a.core.reason==UV_STOP);
 battery_mv=3700;advance(2000000);assert(!a.core.out.run_allow);
 release();press();advance(PUP_LONG_US);pulse();assert(a.phase==ON);
}
static void epoch_overflow(void) {
    init();a.epoch=UINT64_MAX;press();assert(a.io_failed && count(SENSE_HIGH)==0 && count(CLK_HIGH)==0);
}
int main(void) {
    TEST(exact_gpio_order);TEST(fullspeed_no_short_press_reclock);TEST(stale_future_epoch_and_settle);
    TEST(qualify_from_actual_samples);TEST(veto_each_clock_phase);TEST(stop_guard_and_no_discharge_dependency);
    TEST(held_key_no_restart_and_sleep);TEST(events_during_stop_and_wake_flags);TEST(every_callback_failure);
    TEST(clock_high_and_scheduler_bounds);TEST(fg_epoch_and_original_event_time);TEST(epoch_overflow);TEST(continuing_inhibit_blocks_rearm);TEST(clock_veto_manual_recovery);TEST(uv_then_button_recovery);TEST(gpio_completion_guards);TEST(missing_or_bad_completion_timestamp);
    printf("%u adapter test groups passed\n",tests);return 0;
}
