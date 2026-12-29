; ================================================================ sound engine, own bank at $8000, once per TV frame
.org $8000
 jmp sndtick
.wram fxp            ; current effect's priority, 0 = none
.zp fxl,2
.wram p1h
.zp muz,24           ; the soundtrack player's own memory
.wram mur,100
sndtick:
 lda sfxq            ; new effect?
 beq @nofx
 tax
 dex
 lda #0
 sta sfxq
 lda FXPR,x
 cmp fxp
 bcc @nofx
 sta fxp
 lda #$ff
 sta p1h
 lda FXL,x
 sta fxl
 lda FXH,x
 sta fxl+1
 lda FXS,x           ; with a delta sample?
 beq @nofx
 tay
 lda DSR-1,y
 sta $4010
 lda DSA-1,y
 sta $4012
 lda DSN-1,y
 sta $4013
 lda #$0f
 sta $4015
 lda #$1f
 sta $4015
 lda #15
 sta dfx
@nofx:
 lda songq            ; a new track: the player in its own bank is started by `sound`
 beq @eff
 tax
 lda #0
 sta songq
 lda SGB-1,x
 sta mbank
 lda SGN-1,x
 sta msng
@eff: lda fxp
 beq @r
 ldy #0
 lda (fxl),y
 bne @fx
 sta fxp
 rts
@fx: sta $4000
 iny
 lda (fxl),y
 asl
 asl
 asl
 sta $4002
 lda (fxl),y
 lsr
 lsr
 lsr
 lsr
 lsr
 ora #8
 cmp p1h
 beq @sh
 sta p1h
 sta $4003
@sh: iny
 lda (fxl),y
 ora #$30
 sta $400C
 iny
 lda (fxl),y
 sta $400E
 lda fxl
 clc
 adc #4
 sta fxl
 bcc @r
 inc fxl+1
@r: rts
.py
import math
def bs(n,l): emit(f'{n}: .byte '+','.join(str(int(v)&255) for v in l))
per=[0]+[min(2047,round(1789773/(16*440*2**((i+32-69)/12))-1)) for i in range(1,72)]
bs('SGB',SGB); bs('SGN',SGN)
bs('FXPR',[f[0] for f in FX]); bs('FXS',[f[1] for f in FX])
emit('FXL: .byte '+','.join(f'<FX{i}' for i in range(len(FX)))); emit('FXH: .byte '+','.join(f'>FX{i}' for i in range(len(FX))))
for i,f in enumerate(FX): bs(f'FX{i}',sum(([v|0x30,p,nv,np_] for v,p,nv,np_ in f[2]),[])+[0])
bs('DSR',[d[0] for d in DS]); emit('DSA: .byte '+','.join(f'(DPCM-$C000)//64+{d[1]}' for d in DS)); bs('DSN',[d[2] for d in DS])
.endpy
sndend:
