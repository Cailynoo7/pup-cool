#ifndef PUP_ADAPTER_H
#define PUP_ADAPTER_H
#include "controller.h"
enum { WAKE_SHUTDOWN_BUTTON=1, RESET_POWER=2, RESET_BROWNOUT=4,
       RESET_WATCHDOG=8, RESET_SOFTWARE=16, RESET_UNKNOWN=32 };
typedef enum { RUN_LOW, CLK_LOW, SENSE_LOW, IO_HIGH_Z,
               IO_ACTIVE, SENSE_HIGH, RUN_HIGH, CLK_HIGH } Action;
/* GPIO operations only, with bounded synchronous completion. Success means
 * command executed, never output voltage measured. IO_HIGH_Z affects switched
 * inputs only; RUN_ALLOW/CLK/SENSE remain driven low. No timer modulation. */
/* HAL writes a fresh monotonic completion timestamp AFTER the GPIO write.
 * CLK_HIGH must atomically veto any latched USB/fault before raising CLK. */
typedef enum { APPLY_OK, APPLY_USB_VETO, APPLY_FAULT_VETO, APPLY_ERROR } ApplyResult;
typedef ApplyResult (*Apply)(void *context, Action, uint64_t *completed_us);
typedef struct {
    bool button;
    /* Already qualified, latched events from the hardware/ISR; not raw levels
     * read from an unpowered RUN domain. Deliver once in an atomic snapshot. */
    bool usb_trip, fault_trip;
} BoardInputs;
typedef struct {
    bool status_valid, usb_present, boost_fault, battery_valid;
    unsigned battery_mv;
    uint64_t sampled_us, epoch;
    bool fg_valid;
    uint64_t fg_at_us;
} SenseSample;
typedef enum { QUIET, SENSING, RUN_SETUP, CLOCK_HIGH, CLOCK_LOW_HOLD,
               ON, STOP_HOLD, STOP_FAILED } AdapterPhase;
typedef struct {
    Controller core; Reason veto_reason; Apply apply; void *context;
    AdapterPhase phase;
    uint64_t last_us, action_done_us, phase_us, sense_us, clock_rise_us, epoch;
    bool sense_applied, run_applied, io_failed, pending_usb, pending_fault;
} Adapter;
void adapter_init(Adapter *, uint64_t now_us, unsigned wake_flags, Apply, void *);
void adapter_step(Adapter *, uint64_t now_us, BoardInputs, SenseSample);
/* Controls are sequenced off and button released; not proof of discharged
 * BOOST_OUT, stopped rotor or a qualified standby current. No sleep is invoked. */
bool adapter_can_sleep(const Adapter *);
#endif
