#include "power_policy.h"
#include <assert.h>
#include <stdio.h>
int main(void){
 PowerPolicy p;power_policy_init(&p,0);
 assert(!power_policy_due(&p,PUP_OFF_IDLE_US-1,true,false));
 assert(power_policy_due(&p,PUP_OFF_IDLE_US,true,false));
 assert(!power_policy_due(&p,2*PUP_OFF_IDLE_US,true,false));
 assert(!power_policy_due(&p,2*PUP_OFF_IDLE_US,false,false));
 assert(power_policy_due(&p,3*PUP_OFF_IDLE_US,true,false));
 power_policy_init(&p,0);
 for(uint64_t t=0;t<10000000;t+=1000)assert(!power_policy_due(&p,t,true,true));
 assert(!power_policy_due(&p,10000000,true,false));
 assert(!power_policy_due(&p,14998999,true,false));
 assert(power_policy_due(&p,14999000,true,false));
 power_policy_init(&p,1000);assert(!power_policy_due(&p,999,true,false));
 assert(!power_policy_due(&p,10000000,true,false));
 /* Real shutdown loses provenance: reset policy must never arm held cold key. */
 Controller c;Inputs in={.button=true,.battery_valid=true,.sense_ready=true,.battery_mv=3700};
 controller_init(&c,0,false);
 for(uint64_t t=0;t<6000000;t+=1000)controller_step(&c,t,in);
 assert(!c.out.run_allow);
 in.button=false;for(uint64_t t=6000000;t<6030000;t+=1000)controller_step(&c,t,in);
 in.button=true;for(uint64_t t=6030000;t<8000000;t+=1000)controller_step(&c,t,in);
 /* Without an adapter clock ack, it is arming, not an automatically running motor. */
 assert(c.state==ARMING && c.out.run_allow);
 puts("PASS idle_window_once_and_rearm");puts("PASS held_key_defers_shutdown");
 puts("PASS backward_clock_blocks_shutdown");puts("PASS reset_release_then_hold");
 puts("4 power-policy test groups passed");return 0;
}
