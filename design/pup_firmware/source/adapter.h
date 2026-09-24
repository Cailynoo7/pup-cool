#ifndef PUP_ADAPTER_H
#define PUP_ADAPTER_H
#include "controller.h"
/* Reset flags are a bitmask; any reset/unknown bit vetoes button wake. */
enum { WAKE_SHUTDOWN_BUTTON=1, RESET_POWER=2, RESET_BROWNOUT=4,
       RESET_WATCHDOG=8, RESET_SOFTWARE=16, RESET_UNKNOWN=32 };
typedef enum { RUN_LOW, CLK_LOW, PWM_SAFE, SENSE_LOW, IO_HIGH_Z,
               IO_ACTIVE, SENSE_HIGH, RUN_HIGH, CLK_PULSE, PWM_MODULATE } Action;
/* PWM_SAFE: disable timer and hold Q1 off. CLK_PULSE: complete one qualified
 * pulse synchronously; argument is unused. PWM_MODULATE arg = MCU high duty. */
typedef bool (*Apply)(void *context, Action action, unsigned argument);
typedef struct {
    bool valid, ready, off;
    uint64_t sampled_ms, epoch;
} PowerEvidence;
typedef struct {
    Controller core; Apply apply; void *context;
    uint64_t epoch, start_ms, stop_ms, last_ms;
    bool stopping, stopped, run_applied, sense_applied, io_failed;
    bool pending_usb, pending_fault;
} Adapter;
void adapter_init(Adapter *, uint64_t now, unsigned wake_flags, Apply, void *);
/* Inputs.power_ready is ignored. Both evidence and safety inputs are supplied
 * from one serialized HAL snapshot. epoch changes at each stop and start. */
void adapter_step(Adapter *, uint64_t now, Inputs, PowerEvidence);
#endif
