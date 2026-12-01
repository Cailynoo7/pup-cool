/* Diagnostic-only branch: never calls RUN_HIGH or CLK_HIGH, no Shutdown. */
#include "adc_diagnostic.h"
volatile AdcDiagnostic pup_adc_diagnostic;
static void adc_diagnostic_run(bool initialized){
 uint32_t id=0,latched=initialized?0:ADC_INIT_ERROR;uint64_t last_publish=0;
 if(initialized){gpio_apply(0,IO_ACTIVE,&last_publish);gpio_apply(0,SENSE_HIGH,&last_publish);delay_us(PUP_ADC_SETTLE_US);}
 for(;;){
  uint64_t start=micros();uint16_t bat=0,ref=0;uint32_t flags=0;
  if(latched)flags=latched;
  else {if(!convert(1,&bat))flags|=ADC_BAT_ERROR;if(!flags && !convert(10,&ref))flags|=ADC_REF_ERROR;}
  uint32_t duration=(uint32_t)(micros()-start);id++;
  if(!last_publish || start-last_publish>=100000 || flags){
   adc_diagnostic_publish(&pup_adc_diagnostic,id,start,bat,ref,*VREFINT_CAL_ADDR,flags,duration,ADC1->CR,ADC1->ISR);
   last_publish=start;
  }
  /* Conversion errors latch: do not silently retry or report stale values. */
  if(flags){latched=flags;low(3);low(4);low(2);domain_on=false;initialized=false;}
  IWDG->KR=0xAAAA;delay_us(1000);
 }
}
