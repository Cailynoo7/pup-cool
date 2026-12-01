/* CMSIS + ST LL definitions; no scheduler, dynamic allocation or PWM. */
#include "stm32c0xx.h"
#include "stm32c0xx_ll_adc.h"
#include "adapter.h"
#include "power_policy.h"
#include "stm32c0xx_ll_pwr.h"
static Adapter app;
static volatile uint64_t timer_base,fg_us;
static volatile uint32_t trips;
static volatile bool domain_on,irq_qualified,fg_seen;
static uint64_t domain_since;
volatile uint32_t pup_reset_flags,pup_fault_reason;
volatile uint32_t pup_shutdown_status,pup_power_flags;
static PowerPolicy power_policy;
uint32_t SystemCoreClock=12000000;
static uint32_t lock(void){uint32_t p=__get_PRIMASK();__disable_irq();return p;}
static void unlock(uint32_t p){__set_PRIMASK(p);}
static uint64_t micros(void){uint32_t p=lock();uint64_t b=timer_base;uint32_t n=TIM3->CNT;if(TIM3->SR&TIM_SR_UIF){b+=65536;n=TIM3->CNT;}unlock(p);return b+n;}
void TIM3_IRQHandler(void){if(TIM3->SR&TIM_SR_UIF){TIM3->SR=~TIM_SR_UIF;timer_base+=65536;}}
void SysTick_Handler(void){}
void EXTI0_1_IRQHandler(void){EXTI->RPR1=1;EXTI->FPR1=1;}
void EXTI4_15_IRQHandler(void){
 uint32_t f=EXTI->FPR1,r=EXTI->RPR1;EXTI->FPR1=f;EXTI->RPR1=r;
 if(irq_qualified){if(f&(1u<<5))trips|=1;if(f&(1u<<8))trips|=2;
 if(f&(1u<<7)){uint64_t now=micros();if(!fg_seen||now-fg_us>=100){fg_us=now;fg_seen=true;}}}
}
static void mode(unsigned pin,unsigned m){GPIOA->MODER=(GPIOA->MODER&~(3u<<(2*pin)))|(m<<(2*pin));GPIOA->PUPDR&=~(3u<<(2*pin));}
static void low(unsigned pin){GPIOA->BSRR=1u<<(pin+16);GPIOA->OTYPER&=~(1u<<pin);GPIOA->OSPEEDR|=3u<<(2*pin);mode(pin,1);}
static void delay_us(uint32_t n){uint64_t t=micros();while(micros()-t<n){}}
void safe_fault(void){
 __disable_irq();RCC->IOPENR|=RCC_IOPENR_GPIOAEN;low(3);low(4);
 /* Keep protection powered: no unverified delayed SENSE removal on fault. */
 for(;;)__NOP(); /* IWDG, when started, resets; next boot requires release. */
}
static ApplyResult gpio_apply(void*ctx,Action op,uint64_t*done){
 (void)ctx;uint32_t p=lock();ApplyResult result=APPLY_OK;
 switch(op){
 case RUN_LOW:low(3);break;case CLK_LOW:low(4);break;
 case SENSE_LOW:irq_qualified=false;EXTI->IMR1&=~((1u<<5)|(1u<<7)|(1u<<8));low(2);domain_on=false;break;
 case IO_HIGH_Z:mode(1,3);mode(5,3);mode(7,3);mode(8,3);mode(11,3);mode(12,3);break;
 case IO_ACTIVE:mode(1,3);mode(5,0);mode(7,0);mode(8,0);mode(11,0);mode(12,0);break;
 case SENSE_HIGH:
  trips=0;fg_seen=false;irq_qualified=false;GPIOA->BSRR=1u<<2;domain_on=true;domain_since=micros();break;
 case RUN_HIGH:GPIOA->BSRR=1u<<3;break;
 case CLK_HIGH:
  /* Atomic ISR latch, pending EXTI and current levels all veto the edge. */
  if(!irq_qualified)result=APPLY_ERROR;
  else {
   uint32_t pending=EXTI->FPR1,levels=GPIOA->IDR;
   if((trips&1)||(pending&(1u<<5))||!(levels&(1u<<5)))result=APPLY_USB_VETO;
   else if((trips&2)||(pending&(1u<<8))||!(levels&(1u<<8)))result=APPLY_FAULT_VETO;
   else {
    GPIOA->BSRR=1u<<4;__DSB();pending=EXTI->FPR1;levels=GPIOA->IDR;
    if((pending&(1u<<5))||!(levels&(1u<<5)))result=APPLY_USB_VETO;
    else if((pending&(1u<<8))||!(levels&(1u<<8)))result=APPLY_FAULT_VETO;
    if(result!=APPLY_OK)GPIOA->BSRR=(1u<<(3+16))|(1u<<(4+16));
   }
  }
  break;
 }
 __DSB();*done=micros();unlock(p);return result;
}
static bool wait_clear(volatile uint32_t*reg,uint32_t mask,uint32_t timeout){uint64_t t=micros();while(*reg&mask)if(micros()-t>timeout)return false;return true;}
static bool adc_init(void){
 RCC->APBENR2|=RCC_APBENR2_ADCEN;ADC1->CFGR2=ADC_CFGR2_CKMODE_1; /* PCLK/4=3MHz */
 ADC1->CFGR1=0; /* fixed, bitmapped channel sequencer */
 ADC1->CR|=ADC_CR_ADVREGEN;delay_us(100);ADC1->CR|=ADC_CR_ADCAL;
 if(!wait_clear(&ADC1->CR,ADC_CR_ADCAL,1000))return false;
 delay_us(10);ADC1->SMPR=ADC_SMPR_SMP1;ADC1_COMMON->CCR|=ADC_CCR_VREFEN;delay_us(100);
 ADC1->ISR=ADC_ISR_ADRDY;ADC1->CR|=ADC_CR_ADEN;
 uint64_t t=micros();while(!(ADC1->ISR&ADC_ISR_ADRDY))if(micros()-t>1000)return false;return true;
}
static bool convert(unsigned channel,uint16_t*out){
 ADC1->ISR=ADC_ISR_CCRDY;
 ADC1->CHSELR=1u<<channel; /* fixed sequencer, one channel */
 uint64_t config_start=micros();
 while(!(ADC1->ISR&ADC_ISR_CCRDY))if(micros()-config_start>300)return false;
 ADC1->ISR=ADC_ISR_EOC|ADC_ISR_EOS|ADC_ISR_OVR;ADC1->CR|=ADC_CR_ADSTART;
 uint64_t t=micros();while(!(ADC1->ISR&ADC_ISR_EOC))if(micros()-t>300){ADC1->CR|=ADC_CR_ADSTP;return false;}
 *out=(uint16_t)ADC1->DR;return true;
}
/* No option byte programming. Unsafe policy is reported, never bypassed. */
static bool shutdown_enter(void){
 if(!(FLASH->OPTR&FLASH_OPTR_nRST_SHDW)){pup_shutdown_status=1;return false;}
 #if defined(PUP_KEEP_DEBUG_AWAKE)
 pup_shutdown_status=2;return false;
#endif
 pup_shutdown_status=0;
 uint32_t primask=lock();
 if(!adapter_can_sleep(&app)||!(GPIOA->IDR&1)||domain_on||trips||
    (GPIOA->ODR&((1u<<2)|(1u<<3)|(1u<<4)))){unlock(primask);return false;}
 RCC->APBENR1|=RCC_APBENR1_PWREN;__DSB();
 PWR->CR3&=~PWR_CR3_EWUP;
 PWR->CR4|=PWR_CR4_WP1; /* PA0 / WKUP1, falling edge */
 PWR->SCR=PWR_SCR_CWUF|PWR_SCR_CSBF;
 PWR->PUCRA=0;PWR->PDCRA=(1u<<2)|(1u<<3)|(1u<<4);PWR->CR3|=PWR_CR3_APC;
 PWR->CR3|=PWR_CR3_EWUP1;
 /* Once wake is armed, never clear WUF again: do not lose a late press. */
 if(!(GPIOA->IDR&1)||(PWR->SR1&PWR_SR1_WUF1)){
  PWR->CR3&=~PWR_CR3_EWUP1;unlock(primask);return false;
 }
 /* Stop ADC/regulator and all ordinary wake sources only after commit checks. */
 ADC1->CR|=ADC_CR_ADDIS;
 if(!wait_clear(&ADC1->CR,ADC_CR_ADEN,1000)){pup_shutdown_status=3;safe_fault();}
 ADC1_COMMON->CCR&=~ADC_CCR_VREFEN;ADC1->CR&=~ADC_CR_ADVREGEN;
 for(unsigned pin=0;pin<16;pin++)mode(pin,3);
 SysTick->CTRL=0;TIM3->DIER=0;TIM3->CR1=0;
 EXTI->IMR1=0;EXTI->EMR1=0;EXTI->RPR1=0xffffffffu;EXTI->FPR1=0xffffffffu;
 NVIC->ICER[0]=0xffffffffu;NVIC->ICPR[0]=0xffffffffu;
 SCB->ICSR=SCB_ICSR_PENDSTCLR_Msk|SCB_ICSR_PENDSVCLR_Msk;
 IWDG->KR=0xAAAA; /* Last refresh. All oscillators stop in real Shutdown. */
 PWR->CR1=(PWR->CR1&~PWR_CR1_LPMS)|LL_PWR_MODE_SHUTDOWN;
 SCB->SCR=(SCB->SCR&~SCB_SCR_SLEEPONEXIT_Msk)|SCB_SCR_SLEEPDEEP_Msk;
 pup_shutdown_status=4;__DSB();__ISB();__WFI();
 /* A pending wake may abort entry. Reset safely; never use a stopped timebase. */
 SCB->SCR&=~SCB_SCR_SLEEPDEEP_Msk;NVIC_SystemReset();return true;
}
#if defined(PUP_ADC_DIAGNOSTICS)
#include "adc_diagnostic.inc"
#endif
int main(void){
 RCC->APBENR1|=RCC_APBENR1_PWREN;__DSB();
 pup_power_flags=PWR->SR1;
 pup_reset_flags=RCC->CSR2;RCC->CSR2|=RCC_CSR2_RMVF;
 RCC->IOPENR|=RCC_IOPENR_GPIOAEN;
 low(3);low(4);low(2);mode(0,0);mode(1,3);mode(6,3); /* PA6 remains disconnected */
 RCC->CR=(RCC->CR&~RCC_CR_HSIDIV)|RCC_CR_HSIDIV_1; /* HSI48 /4, reset HSI source */
 RCC->APBENR1|=RCC_APBENR1_TIM3EN;TIM3->PSC=11;TIM3->ARR=65535;TIM3->EGR=TIM_EGR_UG;TIM3->SR=0;TIM3->DIER=TIM_DIER_UIE;TIM3->CR1=TIM_CR1_CEN;
 NVIC_SetPriority(TIM3_IRQn,0);NVIC_EnableIRQ(TIM3_IRQn);SysTick_Config(12000);
 EXTI->EXTICR[0]=0;EXTI->EXTICR[1]=0;EXTI->EXTICR[2]=0; /* PA0/5/7/8 */
 EXTI->FTSR1|=1u|(1u<<5)|(1u<<7)|(1u<<8);EXTI->RTSR1|=1u;EXTI->IMR1|=1;
 NVIC_SetPriority(EXTI4_15_IRQn,1);NVIC_EnableIRQ(EXTI4_15_IRQn);NVIC_EnableIRQ(EXTI0_1_IRQn);
 __enable_irq();
 IWDG->KR=0xCCCC;IWDG->KR=0x5555;IWDG->PR=6;IWDG->RLR=124;
 if(!wait_clear(&IWDG->SR,0x7,10000))safe_fault();
 IWDG->KR=0xAAAA;
 #if defined(PUP_ADC_DIAGNOSTICS)
 adc_diagnostic_run(adc_init());
#endif
 if(!adc_init())safe_fault();
 /* Shutdown loses provenance: every boot requires release; never infer wake by key. */
 adapter_init(&app,micros(),RESET_UNKNOWN,gpio_apply,0);
 power_policy_init(&power_policy,micros());
 SenseSample sample={0};uint64_t last_sample=0;bool adc_failed=false;
 for(;;){
  uint64_t now=micros();
  if(domain_on && now-domain_since>=PUP_ADC_SETTLE_US && !irq_qualified){
   uint32_t p=lock();EXTI->FPR1=(1u<<5)|(1u<<7)|(1u<<8);EXTI->RPR1=(1u<<5)|(1u<<7)|(1u<<8);irq_qualified=true;EXTI->IMR1|=(1u<<5)|(1u<<7)|(1u<<8);unlock(p);
  }
  if(domain_on&&irq_qualified&&now-last_sample>=1000){
   uint16_t bat=0,ref=0;bool good=!adc_failed&&convert(1,&bat)&&convert(10,&ref);if(!good)adc_failed=true;uint32_t cal=*VREFINT_CAL_ADDR;
   sample=(SenseSample){.status_valid=true,.usb_present=!(GPIOA->IDR&(1u<<5)),.boost_fault=!(GPIOA->IDR&(1u<<8)),
    .battery_valid=good&&ref>0&&cal>0&&cal<4096&&bat<4095,.sampled_us=now,.epoch=app.epoch};
   if(sample.battery_valid){uint32_t vdda=3000u*cal/ref;sample.battery_valid=vdda>=2200&&vdda<=3600;if(sample.battery_valid)sample.battery_mv=2u*bat*vdda/4095u;}
   last_sample=now;
  }
  uint32_t p=lock();BoardInputs in={.button=!(GPIOA->IDR&1),.usb_trip=(trips&1)!=0,.fault_trip=(trips&2)!=0};trips=0;
  sample.fg_valid=fg_seen;sample.fg_at_us=fg_us;unlock(p);
  adapter_step(&app,micros(),in,sample);pup_fault_reason=app.core.reason;
  IWDG->KR=0xAAAA; /* only main-loop progress services watchdog */
  bool idle=adapter_can_sleep(&app);
  if(power_policy_due(&power_policy,micros(),idle,!(GPIOA->IDR&1))) {
   if(!shutdown_enter() && pup_shutdown_status==0)power_policy_init(&power_policy,micros());
  }
  if(idle)__WFI();else delay_us(100);
 }
}
