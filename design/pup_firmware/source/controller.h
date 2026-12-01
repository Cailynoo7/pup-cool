#ifndef PUP_CONTROLLER_H
#define PUP_CONTROLLER_H
#include <stdbool.h>
#include <stdint.h>
#include "timing.h"
typedef enum { OFF, QUALIFY, ARMING, STARTUP, RUNNING, LOCKOUT } State;
typedef enum {
    NONE, USER_STOP, USB_STOP, HW_STOP, UV_STOP, FG_STOP,
    ARM_TIMEOUT, BAD_TIME, SENSOR_INVALID, NOT_QUALIFIED,
    BAD_START_EVIDENCE, SERVICE_GAP, IO_FAILURE
} Reason;
typedef struct {
    bool button, usb, hw_fault;
    bool sense_ready, battery_valid, clocked, fg_edge;
    unsigned battery_mv;
    uint64_t clocked_at_us, fg_at_us;
} Inputs;
typedef struct { bool sense_enable, run_allow; } Outputs;
typedef struct {
    State state; Reason reason;
    bool raw, stable, armed, consumed, qualifying, low_active;
    uint64_t last_us, raw_since_us, pressed_us, phase_us;
    uint64_t qualified_since_us, low_since_us, fg_last_us;
    Outputs out;
} Controller;
/* Only a positively identified controlled-Shutdown button wake permits true.
 * All other resets require stable release followed by a new long press. */
void controller_init(Controller *, uint64_t now_us, bool wake_by_button);
void controller_step(Controller *, uint64_t now_us, Inputs);
void controller_abort(Controller *, Reason);
#endif
