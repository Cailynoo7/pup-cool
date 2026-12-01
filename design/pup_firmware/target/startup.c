#include <stdint.h>
extern uint32_t _estack,_sidata,_sdata,_edata,_sbss,_ebss;
int main(void);
void safe_fault(void);
void Reset_Handler(void){uint32_t*s=&_sidata;for(uint32_t*d=&_sdata;d<&_edata;)*d++=*s++;for(uint32_t*d=&_sbss;d<&_ebss;)*d++=0;main();safe_fault();}
void Default_Handler(void){safe_fault();}
void SysTick_Handler(void);
void TIM3_IRQHandler(void);
void EXTI4_15_IRQHandler(void);
void EXTI0_1_IRQHandler(void);
__attribute__((section(".isr_vector"),used))
void (*const vectors[48])(void)={
 (void(*)(void))&_estack,
 Reset_Handler,
 Default_Handler,
 Default_Handler,
 0,
 0,
 0,
 0,
 0,
 0,
 0,
 Default_Handler,
 0,
 0,
 Default_Handler,
 SysTick_Handler,
 Default_Handler,
 Default_Handler,
 Default_Handler,
 Default_Handler,
 Default_Handler,
 EXTI0_1_IRQHandler,
 Default_Handler,
 EXTI4_15_IRQHandler,
 Default_Handler,
 Default_Handler,
 Default_Handler,
 Default_Handler,
 Default_Handler,
 Default_Handler,
 Default_Handler,
 Default_Handler,
 TIM3_IRQHandler,
 Default_Handler,
 Default_Handler,
 Default_Handler,
 Default_Handler,
 Default_Handler,
 Default_Handler,
 Default_Handler,
 Default_Handler,
 Default_Handler,
 Default_Handler,
 Default_Handler,
 Default_Handler,
 Default_Handler,
 Default_Handler,
 Default_Handler
};
