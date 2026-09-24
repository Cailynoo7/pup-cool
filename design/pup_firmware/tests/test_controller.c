#include "controller.h"
#include <assert.h>
#include <stdio.h>
static Controller c;
static Inputs i;
static uint64_t t;
static unsigned tests;
static void step(unsigned dt) { t+=dt; controller_step(&c,t,i); }
static void reset(void) {
    t=0; i=(Inputs){.uv_ok=true,.power_ready=true,.battery_valid=true,.battery_mv=3700};
    controller_init(&c,t,false); step(20);
}
static void press(void) { i.button=true; step(0); step(20); }
static void release(void) { i.button=false; step(0); step(20); }
static void running(void) { reset(); press(); step(1500); assert(c.state==WAIT_POWER); step(1); step(300); assert(c.state==RUNNING); release(); }
static void safe(void) { assert(!c.out.run_allow && !c.out.clock_event && !c.out.sense_enable && c.out.fan_duty==0); }
#define TEST(name) do { name(); ++tests; puts("PASS " #name); } while(0)
static void short_off(void) { reset(); press(); step(1499); assert(!c.out.run_allow); release(); assert(c.state==OFF); safe(); }
static void threshold_and_startup(void) {
 reset();press();step(1499);assert(c.state==QUALIFY);step(1);
 assert(c.state==WAIT_POWER && c.out.clock_event && c.out.fan_duty==100);
 step(1); assert(c.state==STARTUP && !c.out.clock_event);
 step(99); assert(c.out.fan_duty==100);step(200);assert(c.state==STARTUP);
 step(1);assert(c.state==RUNNING && c.out.fan_duty==40);
 release();assert(c.speed==0); /* start release must not be a short press */
}
static void three_speeds(void) { running(); for(unsigned n=1;n<=3;n++){press();release();assert(c.speed==n%3);} assert(c.out.fan_duty==40); }
static void long_off_once(void) {
 running();press(); i.fg_edge=true;step(1499);assert(c.state==RUNNING);step(1);safe();
 step(4000);safe();release();press();step(1500);assert(c.state==WAIT_POWER);
}
static void bounce(void) {
 reset(); for(unsigned n=0;n<8;n++){i.button=!i.button;step(5);}step(20);assert(c.state==OFF);
 press();step(100);release();safe();
}
static void usb_priority_and_rearm(void) {
 reset();press();step(1499);i.usb=true;step(1);safe();assert(c.reason==USB_STOP);
 i.usb=false;step(5000);safe();release();press();step(1500);assert(c.out.clock_event);
}
static void usb_all_phases(void) {
 State phases[]={QUALIFY,WAIT_POWER,STARTUP,RUNNING};
 for(unsigned k=0;k<4;k++) {
  reset();press();if(k>=1)step(1500);if(k>=2)step(1);if(k>=3)step(300);
  assert(c.state==phases[k]);i.usb=true;step(0);safe();i.usb=false;step(2000);safe();
 }
}
static void faults_no_restart(void) {
 running();i.hw_fault=true;step(0);safe();i.hw_fault=false;step(2000);safe();
 press();step(1500);assert(c.state==WAIT_POWER);step(1);i.uv_ok=false;step(1);safe();
 i.uv_ok=true;step(3000);safe();
}
static void eligibility(void) {
 reset();i.battery_mv=3499;press();step(1500);safe();i.battery_mv=3500;step(1000);safe();
 release();press();step(1500);assert(c.state==WAIT_POWER);
}
static void uv_continuous(void) {
 running();i.fg_edge=true;i.battery_mv=3299;step(0);step(999);assert(c.out.run_allow);
 i.battery_mv=3300;step(0);i.battery_mv=3299;step(0);step(999);assert(c.out.run_allow);
 step(1);safe();assert(c.reason==UV_STOP);i.battery_mv=3700;step(2000);safe();
}
static void fg_timeout(void) {
 reset();press();step(1500);step(1);step(300);step(999);assert(c.state==RUNNING);
 step(1);safe();assert(c.reason==FG_STOP);
 running();i.fg_edge=true;step(900);i.fg_edge=false;step(999);assert(c.out.run_allow);step(1);safe();
}
static void readiness(void) {
 reset();i.power_ready=false;press();step(1500);step(999);assert(c.state==WAIT_POWER);step(1);safe();
 assert(c.reason==POWER_TIMEOUT);
 running();i.power_ready=false;step(0);safe();
}
static void reset_held_and_wake(void) {
 reset();i.button=true;controller_init(&c,t,false);step(0);step(20);step(3000);safe();
 release();press();step(1500);assert(c.out.clock_event);
 controller_init(&c,t,false);safe();step(5000);safe();
 controller_init(&c,t,true);step(0);step(20);step(1500);assert(c.state==WAIT_POWER);
}
static void bad_time_and_invalid_sensor(void) {
 running();controller_step(&c,t-1,i);safe();assert(c.reason==BAD_TIME);
 running();i.battery_valid=false;step(0);safe();assert(c.reason==SENSOR_INVALID);
}
static void extended_time(void) {
 reset();t=UINT64_C(4294967200);controller_init(&c,t,false);step(20);press();step(1500);
 assert(c.state==WAIT_POWER); /* extended clock survives 32-bit boundary */
}
static void randomized_invariants(void) {
 unsigned seed=7;reset();
 for(unsigned n=0;n<100000;n++) {
  seed=1664525u*seed+1013904223u;
  i.button=(seed&1)!=0;i.usb=(seed%31)==0;i.hw_fault=(seed%37)==0;
  i.uv_ok=(seed%41)!=0;i.fg_edge=(seed%3)==0;step(seed%100);
  if(i.usb||i.hw_fault) safe();
  if(c.out.clock_event) assert(c.state==WAIT_POWER && c.out.run_allow && !i.usb && !i.hw_fault && i.uv_ok);
  if(!c.out.run_allow) assert(c.out.fan_duty==0);
  assert(c.speed<3);
 }
}
int main(void) {
 TEST(short_off);TEST(threshold_and_startup);TEST(three_speeds);TEST(long_off_once);
 TEST(bounce);TEST(usb_priority_and_rearm);TEST(usb_all_phases);TEST(faults_no_restart);
 TEST(eligibility);TEST(uv_continuous);TEST(fg_timeout);TEST(readiness);
 TEST(reset_held_and_wake);TEST(bad_time_and_invalid_sensor);TEST(extended_time);TEST(randomized_invariants);
 printf("%u test groups passed\n",tests);return 0;
}
