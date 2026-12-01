#include "power_policy.h"
void power_policy_init(PowerPolicy *p,uint64_t now){p->last_busy_us=now;p->attempted=false;}
bool power_policy_due(PowerPolicy *p,uint64_t now,bool safe,bool down){
 if(now<p->last_busy_us){p->attempted=true;return false;}
 if(!safe||down){p->last_busy_us=now;p->attempted=false;return false;}
 if(!p->attempted&&now-p->last_busy_us>=PUP_OFF_IDLE_US){p->attempted=true;return true;}
 return false;
}
