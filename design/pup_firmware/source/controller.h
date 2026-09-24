#ifndef PUP_CONTROLLER_H
#define PUP_CONTROLLER_H
#include <stdbool.h>
#include <stdint.h>
typedef enum { OFF, QUALIFY, WAIT_POWER, STARTUP, RUNNING, LOCKOUT } State;
typedef enum { NONE, USER_STOP, USB_STOP, HW_STOP, UV_STOP, FG_STOP, POWER_TIMEOUT, BAD_TIME, SENSOR_INVALID } Reason;
typedef struct {
    bool button, usb, hw_fault, uv_ok, power_ready, battery_valid, fg_edge;
    unsigned battery_mv;
} Inputs;
typedef struct {
    bool sense_enable, run_allow, clock_event;
    unsigned fan_duty; /* logical fan HIGH %, NOT inverted MCU pin duty */
} Outputs;
typedef struct {
    State state; Reason reason; unsigned speed;
    bool raw, stable, armed, consumed, low_active;
    uint64_t last, raw_since, pressed, phase, low_since, fg_last;
    Outputs out;
} Controller;
/* wake_by_button=true ONLY for an explicitly identified shutdown-button wake.
 * Reset/brownout/watchdog must use false. now is extended monotonic milliseconds. */
void controller_init(Controller *c, uint64_t now, bool wake_by_button);
void controller_step(Controller *c, uint64_t now, Inputs i);
#endif
