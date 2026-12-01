#!/usr/bin/env python3
"""Build with Zig 0.14.1 (Clang/LLD), or ARM_CC=arm-none-eabi-gcc.
Outputs default to /tmp/pup-firmware-build; never invokes PCB exporters.
"""
import pathlib,os,subprocess,sys,json,hashlib,struct,tempfile
D=pathlib.Path(__file__).resolve().parent
diagnostic=os.environ.get('PUP_ADC_DIAG')=='1'
out=pathlib.Path(os.environ.get('PUP_BUILD_DIR',str(D/('adc-diagnostic/artifacts' if diagnostic else 'artifacts'))))
if diagnostic and out.resolve()==(D/'artifacts').resolve():raise SystemExit('Refusing to overwrite formal candidate with diagnostic image')
out.mkdir(parents=True,exist_ok=True)
os.environ.setdefault('ZIG_GLOBAL_CACHE_DIR',str(pathlib.Path(tempfile.gettempdir())/'pup-zig-global'))
os.environ.setdefault('ZIG_LOCAL_CACHE_DIR',str(pathlib.Path(tempfile.gettempdir())/'pup-zig-local'))
zig=os.environ.get('ZIG','zig');cc=[zig,'cc','-target','thumb-freestanding-eabi','-mcpu=cortex_m0plus']
if os.environ.get('ARM_CC'):cc=[os.environ['ARM_CC'],'-mcpu=cortex-m0plus','-mthumb']
flags=['-Os','-std=c99','-ffreestanding','-fno-builtin','-ffunction-sections','-fdata-sections','-Wall','-Wextra','-Werror','-DSTM32C011xx']

if diagnostic:flags+=['-DPUP_ADC_DIAGNOSTICS=1']
if os.environ.get('PUP_DEBUG_AWAKE')=='1':flags+=['-DPUP_KEEP_DEBUG_AWAKE=1']
for p in ['source','target/include','vendor/cmsis-device-c0/Include','vendor/CMSIS/Core/Include','vendor/stm32c0xx-hal-driver/Inc']:flags+=['-I'+str(D/p)]
sources=[D/p for p in ['source/controller.c','source/adapter.c','source/power_policy.c','target/main.c','target/startup.c','target/runtime.c']]
if diagnostic:sources+=[D/'source/adc_diagnostic.c']
stem='pup-adc-static' if diagnostic else 'pup-fullspeed'
elf=out/(stem+'.elf')
cmd=cc+flags+list(map(str,sources))+['-nostdlib','-Wl,-T,'+str(D/'target/link.ld'),'-Wl,--gc-sections','-Wl,-e,Reset_Handler','-o',str(elf)]
if os.environ.get('ARM_CC'):cmd+=['-lgcc']
subprocess.run(cmd,check=True)
b=elf.read_bytes();assert b[:6]==b'\x7fELF\x01\x01'
h=struct.unpack_from('<16sHHIIIIIHHHHHH',b);assert h[2]==40
undef=[];symbols={}
for idx in range(h[12]):
 sh=struct.unpack_from('<IIIIIIIIII',b,h[6]+idx*h[11])
 if sh[1]!=2:continue
 strings=struct.unpack_from('<IIIIIIIIII',b,h[6]+sh[6]*h[11]);names=b[strings[4]:strings[4]+strings[5]]
 for off in range(sh[4],sh[4]+sh[5],sh[9]):
  no,val,size,info,other,ndx=struct.unpack_from('<IIIBBH',b,off)
  symbols[names[no:].split(b'\x00')[0].decode()]=val
  if ndx==0 and info>>4==1:undef.append(names[no:].split(b'\x00')[0].decode())
assert not undef,undef
flash=bytearray();ram_end=0x20000000
for n in range(h[10]):
 ph=struct.unpack_from('<IIIIIIII',b,h[5]+n*h[9]);typ,off,va,pa,fs,ms,fl,align=ph
 if typ!=1:continue
 if 0x08000000<=pa<0x08004000 and fs:
  end=pa-0x08000000+fs
  if end>len(flash):flash.extend(b'\xff'*(end-len(flash)))
  flash[pa-0x08000000:end]=b[off:off+fs]
 if 0x20000000<=va<0x20001800:ram_end=max(ram_end,va+ms)
assert len(flash)<=16384 and ram_end+1024<=0x20001800
sp,reset=struct.unpack_from('<II',flash)
assert h[4]==reset
assert sp==0x20001800 and reset&1 and 0x08000000<=reset<0x08004000
(out/(stem+'.bin')).write_bytes(flash)
# Intel HEX, 16-byte data records, flash base 0x0800xxxx.
def rec(addr,typ,data):
 a=bytes([len(data),addr>>8,addr&255,typ])+data
 return ':'+a.hex().upper()+f'{(-sum(a))&255:02X}'
lines=[rec(0,4,bytes([8,0]))]+[rec(i,0,flash[i:i+16]) for i in range(0,len(flash),16)]+[rec(0,1,b'')]
(out/(stem+'.hex')).write_text('\n'.join(lines)+'\n')
report={'target':'STM32C011F4U6','flash_bytes':len(flash),'flash_limit':16384,'static_ram_bytes':ram_end-0x20000000,'ram_limit':6144,'stack_reserved_min':1024,'initial_sp':hex(sp),'reset_vector':hex(reset),'undefined_link_symbols':0,'compiler':subprocess.check_output(cc[:1]+(['version'] if not os.environ.get('ARM_CC') else ['--version']),text=True).strip(),'outputs':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in out.glob(stem+'.*')},'hardware_tested':False,'shutdown_enabled':not diagnostic and os.environ.get('PUP_DEBUG_AWAKE')!='1','image_role':'ADC_STATIC_BENCH_MOTOR_INHIBITED' if diagnostic else 'FORMAL_FULLSPEED_CANDIDATE'}
if diagnostic:report['telemetry']={'symbol':'pup_adc_diagnostic','address':hex(symbols['pup_adc_diagnostic']),'size_bytes':64,'schema_version':1}
(out/'build-report.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
