#include "adc_diagnostic.h"
#include <assert.h>
#include <stdio.h>
int main(void){
 volatile AdcDiagnostic f={0};
 adc_diagnostic_publish(&f,1,0x100000001ULL,2706,1607,1500,0,100,3,4);
 assert(f.magic==0x50414443 && f.version==1 && f.seq_begin==2 && f.seq_end==2);
 assert(f.time_hi==1 && f.time_lo==1 && f.sample_id==1);
 assert(f.vdda_mv==2800 && f.battery_mv==3700 && !f.flags);puts("PASS nominal_same_integer_formula");
 for(unsigned k=0;k<4096;k++){
  adc_diagnostic_publish(&f,k,k,k,1607,1500,0,0,0,0);
  if(k<4095)assert(f.battery_mv==2u*k*2800/4095 && !f.flags);else assert(f.flags&ADC_RAIL);
 }puts("PASS full_battery_code_range");
 adc_diagnostic_publish(&f,2,2,2000,0,1500,0,0,0,0);assert(f.flags&ADC_RAIL);assert(f.battery_mv==UINT32_MAX);
 adc_diagnostic_publish(&f,3,3,2000,1607,0,0,0,0,0);assert(f.flags&ADC_CAL_ERROR);
 adc_diagnostic_publish(&f,4,4,2000,1607,4096,0,0,0,0);assert(f.flags&ADC_CAL_ERROR);
 adc_diagnostic_publish(&f,5,5,2000,1,1500,0,0,0,0);assert(f.flags&ADC_VDDA_ERROR);puts("PASS invalid_inputs_no_divide_by_zero");
 adc_diagnostic_publish(&f,6,6,2000,1607,1500,ADC_REF_ERROR,0,0,0);assert(f.flags==ADC_REF_ERROR && f.battery_mv==UINT32_MAX);puts("PASS errors_never_publish_valid_voltage");
 f.seq_begin=0xfffffffe;adc_diagnostic_publish(&f,7,7,2000,1607,1500,0,0,0,0);assert(f.seq_begin==2 && f.seq_end==2);puts("PASS sequence_wrap");
 return 0;
}
