#ifndef PUP_ADC_DIAGNOSTIC_H
#define PUP_ADC_DIAGNOSTIC_H
#include <stdint.h>
#include <stdbool.h>
enum { ADC_INIT_ERROR=1, ADC_BAT_ERROR=2, ADC_REF_ERROR=4, ADC_CAL_ERROR=8, ADC_RAIL=16, ADC_VDDA_ERROR=32 };
/* Exactly 16 little-endian words. Both sequence words must match and be even. */
typedef struct {
 uint32_t magic,version,seq_begin,sample_id,time_lo,time_hi;
 uint32_t raw_bat,raw_ref,cal,vdda_mv,battery_mv,flags,duration_us,adc_cr,adc_isr,seq_end;
} AdcDiagnostic;
void adc_diagnostic_publish(volatile AdcDiagnostic *out,uint32_t id,uint64_t at,
 uint32_t bat,uint32_t ref,uint32_t cal,uint32_t flags,uint32_t duration,uint32_t cr,uint32_t isr);
#endif
