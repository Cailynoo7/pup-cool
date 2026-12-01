#include "adc_diagnostic.h"
typedef char frame_size_check[sizeof(AdcDiagnostic)==64?1:-1];
void adc_diagnostic_publish(volatile AdcDiagnostic *o,uint32_t id,uint64_t at,
 uint32_t bat,uint32_t ref,uint32_t cal,uint32_t flags,uint32_t duration,uint32_t cr,uint32_t isr){
 uint32_t vdda=UINT32_MAX,mv=UINT32_MAX;
 if(cal==0 || cal>=4096)flags|=ADC_CAL_ERROR;
 if(bat>=4095 || ref==0 || ref>=4096)flags|=ADC_RAIL;
 if(!flags){vdda=3000u*cal/ref;if(vdda<2200 || vdda>3600)flags|=ADC_VDDA_ERROR;else mv=2u*bat*vdda/4095u;}
 uint32_t seq=(o->seq_begin+2u)&~1u;if(!seq)seq=2;
 o->seq_begin=seq|1u;o->seq_end=seq|1u;
 o->magic=0x50414443;o->version=1;o->sample_id=id;o->time_lo=(uint32_t)at;o->time_hi=(uint32_t)(at>>32);
 o->raw_bat=bat;o->raw_ref=ref;o->cal=cal;o->vdda_mv=vdda;o->battery_mv=mv;
 o->flags=flags;o->duration_us=duration;o->adc_cr=cr;o->adc_isr=isr;
 o->seq_end=seq;o->seq_begin=seq;
}
