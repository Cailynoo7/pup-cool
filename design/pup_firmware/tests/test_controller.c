#include "controller.h"
#include <assert.h>
#include <stdio.h>
static Controller c;static Inputs i;static uint64_t t;static unsigned tests;
static void at(uint64_t now) { t=now;controller_step(&c,t,i); }
static void advance(uint64_t dt) {
    uint64_t end=t+dt;
    while(t<end) at(end-t>1000?t+1000:end);
}
static void reset(void) {
    t=0;i=(Inputs){.sense_ready=true,.battery_valid=true,.battery_mv=3700};
    controller_init(&c,t,false);advance(PUP_DEBOUNCE_US);
}
static void press(void) { i.button=true;at(t);advance(PUP_DEBOUNCE_US); }
static void release(void) { i.button=false;at(t);advance(PUP_DEBOUNCE_US); }
static void safe(void) { assert(!c.out.run_allow && !c.out.sense_enable); }
static void arm(void) { reset();press();advance(PUP_LONG_US);assert(c.state==ARMING); }
static void clocked(void) { i.clocked=true;i.clocked_at_us=t;at(t);assert(c.state==STARTUP); }
static void running(void) {
    arm();clocked();advance(PUP_FG_MASK_US);assert(c.state==RUNNING);release();
}
#define TEST(f) do{f();++tests;puts("PASS " #f);}while(0)
static void fullspeed_only(void) {
    running();uint64_t start=i.clocked_at_us;
    for(unsigned n=0;n<8;n++) {
        i.fg_edge=true;i.fg_at_us=t;press();release();
        assert(c.state==RUNNING && c.out.run_allow && c.out.sense_enable);
        assert(c.phase_us==start); /* short presses cannot request another clock */
    }
}
static void long_threshold_and_release(void) {
    reset();press();advance(PUP_LONG_US-1);assert(c.state==QUALIFY);advance(1);assert(c.state==ARMING);
    reset();press();advance(PUP_LONG_US-1);i.button=false;advance(1);safe();assert(c.state==OFF);
    reset();press();advance(PUP_LONG_US-1);release();safe();
}
static void qualification_window(void) {
    reset();press();i.sense_ready=false;advance(PUP_LONG_US-PUP_QUALIFY_US);
    i.sense_ready=true;at(t);advance(PUP_QUALIFY_US-1);assert(c.state==QUALIFY);
    advance(1);assert(c.state==ARMING);
    reset();press();advance(PUP_LONG_US-100);i.battery_mv=3499;at(t);i.battery_mv=3500;at(t);
    advance(100);assert(c.reason==NOT_QUALIFIED);safe();
    reset();press();i.battery_mv=3499;advance(PUP_LONG_US);assert(c.reason==UV_STOP);
    i.battery_mv=3700;advance(2000000);safe();release();press();advance(PUP_LONG_US);assert(c.state==ARMING);
}
static void startup_mask_and_fg_loss(void) {
    arm();clocked();uint64_t rise=t;
    i.fg_edge=true;i.fg_at_us=rise;advance(PUP_FG_MASK_US-1);assert(c.state==STARTUP);
    advance(1);assert(c.state==RUNNING);advance(PUP_FG_LOSS_US-1);assert(c.out.run_allow);
    advance(1);assert(c.reason==FG_STOP);safe();
    running();i.fg_edge=true;i.fg_at_us=t;at(t);uint64_t edge=t;
    advance(PUP_FG_LOSS_US-1);assert(c.out.run_allow); /* replaying same FG must not refresh */
    i.fg_at_us=t+10;advance(1);assert(t==edge+PUP_FG_LOSS_US);assert(c.reason==FG_STOP);
}
static void late_fg_cannot_hide_timeout(void) {
    running();i.fg_edge=true;i.fg_at_us=t;at(t);uint64_t edge=t;
    advance(PUP_FG_LOSS_US-1);i.fg_at_us=edge+PUP_FG_LOSS_US;advance(1);
    assert(c.reason==FG_STOP);safe();
}
static void fresh_fg(void) {
    running();i.fg_edge=true;
    for(unsigned n=0;n<5;n++) { advance(500000);i.fg_at_us=t;at(t);assert(c.out.run_allow); }
    i.fg_edge=false;advance(PUP_FG_LOSS_US);assert(c.reason==FG_STOP);
}
static void long_off_once(void) {
    running();press();i.fg_edge=true;
    for(unsigned n=0;n<1500;n++) { i.fg_at_us=t;advance(1000); }
    safe();assert(c.reason==USER_STOP);advance(3000000);safe();
    release();press();advance(PUP_LONG_US);assert(c.state==ARMING);
}
static void veto_all_phases(void) {
    for(unsigned phase=0;phase<4;phase++) for(unsigned fault=0;fault<2;fault++) {
        reset();press();if(phase>=1)advance(PUP_LONG_US);if(phase>=2)clocked();if(phase>=3)advance(PUP_FG_MASK_US);
        i.usb=!fault;i.hw_fault=fault;at(t);safe();assert(c.state==LOCKOUT);
        i.usb=false;i.hw_fault=false;advance(2000000);safe();
        release();press();advance(PUP_LONG_US);assert(c.state==ARMING);
    }
    reset();press();advance(PUP_LONG_US-1);i.usb=true;advance(1);safe();assert(c.reason==USB_STOP);
}
static void uv_continuous(void) {
    running();i.fg_edge=true;i.fg_at_us=t;i.battery_mv=3299;at(t);
    advance(PUP_UV_DELAY_US-1);assert(c.out.run_allow);i.battery_mv=3300;at(t);
    i.battery_mv=3299;i.fg_at_us=t;at(t);advance(PUP_UV_DELAY_US-1);assert(c.out.run_allow);
    advance(1);assert(c.reason==UV_STOP);safe();i.battery_mv=3700;advance(2000000);safe();
}
static void clock_ack_and_timeout(void) {
    arm();advance(PUP_ARM_TIMEOUT_US-1);assert(c.state==ARMING);advance(1);assert(c.reason==ARM_TIMEOUT);
    arm();i.clocked=true;i.clocked_at_us=t-1;at(t);assert(c.reason==BAD_START_EVIDENCE);
    arm();i.clocked=true;i.clocked_at_us=t+1;at(t);assert(c.reason==BAD_START_EVIDENCE);
    arm();clocked();i.clocked=false;at(t);assert(c.reason==BAD_START_EVIDENCE);
    arm();clocked();i.clocked_at_us++;at(t);assert(c.reason==BAD_START_EVIDENCE);
}
static void invalid_sample_and_service(void) {
    arm();i.battery_valid=false;at(t);safe();assert(c.reason==SENSOR_INVALID);
    arm();i.sense_ready=false;at(t);safe();
    arm();at(t+PUP_SERVICE_MAX_GAP_US+1);assert(c.reason==SERVICE_GAP);safe();
    arm();at(t-1);assert(c.reason==BAD_TIME);safe();
}
static void resets_and_bounce(void) {
    reset();i.button=true;controller_init(&c,t,false);at(t);advance(2000000);safe();
    release();press();advance(PUP_LONG_US);assert(c.state==ARMING);
    controller_init(&c,t,true);at(t);advance(PUP_DEBOUNCE_US+PUP_LONG_US);assert(c.state==ARMING);
    reset();for(unsigned n=0;n<8;n++) { i.button=!i.button;advance(5000); }advance(20000);safe();
}
static void extended_microsecond_clock(void) {
    reset();t=UINT64_C(4294967000);controller_init(&c,t,false);advance(20000);press();advance(PUP_LONG_US);
    assert(c.state==ARMING && t>UINT64_C(4294967295));
}
static void randomized_invariants(void) {
    unsigned seed=19;reset();
    for(unsigned n=0;n<100000;n++) {
        seed=1664525u*seed+1013904223u;
        i.button=(seed&1)!=0;i.usb=seed%101==0;i.hw_fault=seed%131==0;
        i.sense_ready=seed%17!=0;i.battery_valid=seed%23!=0;i.battery_mv=3200+seed%700;
        i.fg_edge=true;i.fg_at_us=t;
        advance(seed%5000+1);
        if(i.usb||i.hw_fault) safe();
        if(c.out.run_allow) assert(c.out.sense_enable && (c.state==ARMING||c.state==STARTUP||c.state==RUNNING));
    }
}
int main(void) {
    TEST(fullspeed_only);TEST(long_threshold_and_release);TEST(qualification_window);
    TEST(startup_mask_and_fg_loss);TEST(fresh_fg);TEST(late_fg_cannot_hide_timeout);TEST(long_off_once);TEST(veto_all_phases);
    TEST(uv_continuous);TEST(clock_ack_and_timeout);TEST(invalid_sample_and_service);
    TEST(resets_and_bounce);TEST(extended_microsecond_clock);TEST(randomized_invariants);
    printf("%u controller test groups passed\n",tests);return 0;
}
