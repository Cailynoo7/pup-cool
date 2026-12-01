#include <stddef.h>
void *memset(void *p,int c,size_t n){unsigned char *d=p;while(n--)*d++=(unsigned char)c;return p;}
void *memcpy(void *p,const void *s,size_t n){unsigned char*d=p;const unsigned char*q=s;while(n--)*d++=*q++;return p;}
void __aeabi_memclr(void*p,size_t n){memset(p,0,n);}
void __aeabi_memclr4(void*p,size_t n){memset(p,0,n);}
void __aeabi_memcpy(void*p,const void*s,size_t n){memcpy(p,s,n);}
void __aeabi_memcpy4(void*p,const void*s,size_t n){memcpy(p,s,n);}
