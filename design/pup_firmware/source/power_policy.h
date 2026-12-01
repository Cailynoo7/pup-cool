#ifndef PUP_POWER_POLICY_H
#define PUP_POWER_POLICY_H
#include "adapter.h"
/* Shutdown loses wake provenance on C011. All boots require release then hold.
 * An idle window permits the second press before re-entering shutdown. */
enum { PUP_OFF_IDLE_US=5000000 };
typedef struct { uint64_t last_busy_us; bool attempted; } PowerPolicy;
void power_policy_init(PowerPolicy *,uint64_t now_us);
bool power_policy_due(PowerPolicy *,uint64_t now_us,bool controls_safe,bool button_down);
#endif
