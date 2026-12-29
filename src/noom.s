; ДЕНИС - an original first-person shooter for the NES (MMC5, 512K PRG, 1M CHR)
; Convex-sector portal renderer: walls are true slanted edges built from edge tiles.
.zp cSl,2
.zp cSh,2
.zp cDl,2
.zp cDh,2
.zp sSl,2
.zp sSh,2
.zp sDl,2
.zp sDh,2
.zp cUl,2
.zp cUh,2
.zp cVl,2
.zp cVh,2
.zp sUl,2
.zp sUh,2
.zp sVl,2
.zp sVh,2
.zp pUl,2
.zp pUh,2
.zp pVl,2
.zp pVh,2
.zp pA,2
.zp pB,2
.zp jv,2
.zp t0
.zp t1
.zp t2
.zp t3
.zp t4
.zp t5
.zp t6
.zp t7
.zp zl
.zp zh
.zp xl
.zp xh
.zp dxl
.zp dxh
.zp dyl
.zp dyh
.zp kzl
.zp kzh
.zp kxl
.zp kxh
.zp pxl
.zp pxh
.zp pyl
.zp pyh
.zp pxh1
.zp pyh1
.zp pang
.zp psec
.zp stamp
.zp hl
.zp hh
.zp sl
.zp sh
.zp kk
.zp idxb
.zp cend
.zp wfN
.zp wfM
.zp wfF
.zp jsel
.zp wi
.zp wend
.zp w0
.zp w1
.zp cL
.zp cR
.zp cursec
.zp qsp
.zp lzl
.zp lzh
.zp rl
.zp rh
.zp mm
; irq / system
.zp zi
.zp vcount
.zp ready
.zp upst
.zp upbuf
.zp curbuf
.zp shownt
.zp uphi
.zp hudrow
.zp ppumask
.zp paldirty
.zp joy
.zp joyold
.zp joynew
.zp nmis
.zp gamemode
.zp rnd,2
.zp ptr,2
.zp ptr2,2
.zp u0
.zp u1
.zp oamp
.zp oi
.zp mxl
.zp mxh
.zp myl
.zp myh
.zp msec
.zp mhit
.zp mcnt
.zp cl
.zp ch
.zp sprbank,6
.zp dispbank,6
.zp fps
.zp sndv
.zp oamsel
.zp mi
.zp me
.zp dispoam
.zp lastv
.zp doorw
.zp mvq

.ram colHH,32
.ram colY,32
.ram colR,32
.ram hudbuf,96
.ram pal,32
.ram stkS,20
.ram stk0,20
.ram stk1,20
.ram lsti,10
.ram lsth,10
.ram hp
.ram ammo
.ram haskey
.ram hasscat
.ram weapon
.ram fireT
.ram hurtT
.ram pickT
.ram msgT
.ram level
.ram foes
.ram bob
.ram turnv
.ram tgt
.ram exitf
.ram started
.ram maxv
.ram frames,2
.ram kills
.ram saveW,3
.ram noise
.ram aimx

.wram vX,256
.wram vY,256
.wram vSt,256
.wram vFl,256
.wram vSx,256
.wram vCol,256
.wram vZl,256
.wram vZh,256
.wram vXl,256
.wram vXh,256
.wram wV0,256
.wram wV1,256
.wram wTy,256
.wram wNb,256
.wram wAng,256
.wram wSh,256
.wram wDr,256
.wram wFt,256
.wram wSm,256
.wram dVt,10
.wram dTx,10
.wram dTy,10
.wram dOn,10
.wram oKd,48
.wram bosses
.wram endT
.wram sSt,64
.wram sEx,64
.wram sSeen,64
.wram oTy,48
.wram oXl,48
.wram oXh,48
.wram oYl,48
.wram oYh,48
.wram oSec,48
.wram oSt,48
.wram oTm,48
.wram oHp,48
.wram oVis,48
.wram oHH,48
.wram oSx,48
.wram oDir,48
.wram oVx,48
.wram oVy,48
.wram nV
.wram nW
.wram nS
.wram nO

BUF0=$300
BUF1=$440
OAM0=$200
OAM1=$700
ALT0=$7A00
ALT1=$7F00
ALTD=$78
MAXO=46
NE=5              ; object types: 0-3 monsters, 4 boss, 5-8 items, 9 projectile
PROJ=9
PLAYER=11            ; not used: the split screen is gone
SIGN=10              ; the blinking 2D over a door
NPROJ=6
; ---- MMC5: 8K program banks (+$80 = ROM), 1K picture banks, sprites and background banked apart
P8=$5114             ; what sits at $8000
PA=$5115             ; at $A000
PC=$5116             ; at $C000 ($E000 never changes)
SPB=$5124            ; four sprite banks at $1000
BGB=$5128            ; four background banks
ILINE=$5203          ; scanline of the next interrupt
ICTL=$5204           ; write $80 = on, read = acknowledge

.org $8000           ; bank 2: gameplay logic, objects, metasprites
.incl objects
.incl logic
.incl msdata
.incl split
; ================================================================ macros via .py
.py
def mset(neg=False): pass
# signed*signed 16x (Y = biased multiplicand) -> A=hi, lo stored
def ss(P,lo):
    emit(f' sec\n lda ({P}Sl),y\n sbc ({P}Dl),y\n sta {lo}\n lda ({P}Sh),y\n sbc ({P}Dh),y')
emit('''
; ---- transform vertex X (cached). camera space, half units 8.8
xform:
 lda stamp
 cmp vSt,x
 bne @go
 rts
@go:
 sta vSt,x
 sec
 lda vX,x
 sbc pxh1
 eor #$80
 sta t0
 sec
 lda vY,x
 sbc pyh1
 eor #$80
 sta t1
 ldy t0''')
ss('c','zl'); emit(' sta zh'); ss('s','xl'); emit(' sta xh\n ldy t1'); ss('s','t2'); emit(' sta t3'); ss('c','t4'); emit(' sta t5')
emit('''
 clc
 lda zl
 adc t2
 sta zl
 lda zh
 adc t3
 sta zh
 clc
 lda zl
 adc kzl
 sta zl
 sta vZl,x
 lda zh
 adc kzh
 sta zh
 sta vZh,x
 sec
 lda xl
 sbc t4
 sta xl
 lda xh
 sbc t5
 sta xh
 clc
 lda xl
 adc kxl
 sta xl
 sta vXl,x
 lda xh
 adc kxh
 sta xh
 sta vXh,x
; flags
 ldy #0
 clc
 lda zl
 adc xl
 lda zh
 adc xh
 bvs @fl0
 bpl @fl0
 iny
@fl0:
 sec
 lda zl
 sbc xl
 lda zh
 sbc xh
 bvs @fl1
 bpl @fl1
 iny
 iny
@fl1:
 tya
 sta vFl,x
 bne @done
 jsr project
 bit split
 bpl *+5
 jsr shift
 sta vSx,x
 lda t6
 sta vCol,x
@done:
 rts
; ---- 16bit value (hi A, lo in t0) -> Y index, page A (0..7)
''')
def idx16(hi,lo):
    emit(f''' lda {hi}
 cmp #8
 bcs @b{hi}
 lsr
 sta t7
 lda {lo}
 ror
 tay
 lda t7
 jmp @c{hi}
@b{hi}:
 tay
 lda SHL3,y
 ldx {lo}
 ora SHR5,x
 sta t7
 lda SHR5,y
 ora #4
 ldy t7
@c{hi}:''')
emit('''
; ---- project xl/xh over zl/zh (|x|<=z): A = screen x (0..255), t6 = column edge 0..32
project:
 stx t5
 jsr logz
 jsr logx
 bcs @cen        ; x==0
 sec
 lda lzl
 sbc t2
 tay
 lda lzh
 sbc t3
 bmi @max
 cmp #8
 bcs @cen
 adc #>EXPT
 adc #1
 sta pA+1
 lda (pA),y
 jmp @off
@max:
 lda #128
@off:
 ldx t5
 bit xh
 bmi @neg
 pha
 clc
 adc #132
 ror
 lsr
 lsr
 sta t6
 pla
 clc
 adc #128
 bcc @r
 lda #255
@r: rts
@neg:
 sta t6
 sec
 lda #132
 sbc t6
 lsr
 lsr
 lsr
 pha
 sec
 lda #128
 sbc t6
 tay
 pla
 sta t6
 tya
 rts
@cen:
 ldx t5
 lda #16
 sta t6
 lda #128
 rts
logz:''')
idx16('zh','zl')
emit(''' clc
 adc #>LOGL
 sta pA+1
 adc #8
 sta pB+1
 lda (pA),y
 sta lzl
 lda (pB),y
 sta lzh
 rts
; log2 |x| -> t2/t3, carry set if x==0
logx:
 lda xh
 bpl @p
 sec
 lda #0
 sbc xl
 sta t0
 lda #0
 sbc xh
 jmp @q
@p:
 sta t1
 lda xl
 sta t0
 lda t1
@q:
 sta t1
 ora t0
 bne @nz
 sec
 rts
@nz:''')
idx16('t1','t0')
emit(''' clc
 adc #>LOGL
 sta pA+1
 adc #8
 sta pB+1
 lda (pA),y
 sta t2
 lda (pB),y
 sta t3
 clc
 rts
; ---- 16bit*signed: rl/rh (unsigned) * A(signed) -> >>7 in t2(lo) t3(hi)
mulR:
 eor #$80
 sta pUl
 sta pUh
 eor #$ff
 sta pVl
 sta pVh
 ldy rl
 sec
 lda (pUl),y
 sbc (pVl),y
 sta t0
 lda (pUh),y
 sbc (pVh),y
 sta t1
 ldy rh
 sec
 lda (pUl),y
 sbc (pVl),y
 sta t2
 lda (pUh),y
 sbc (pVh),y
 sta t3
 ldy #0
 lda t1
 bpl @s
 dey
@s:
 clc
 adc t2
 sta t2
 tya
 adc t3
 sta t3
 asl t0
 rol t2
 rol t3
 rts
; ---- set frame trig from pang; compute rotation constants
settrig:
 ldy pang
 lda SINT,y
 eor #$80
 sta sSl
 sta sSh
 sta sUl
 sta sUh
 eor #$ff
 sta sDl
 sta sDh
 sta sVl
 sta sVh
 lda SINT+64,y
 eor #$80
 sta cSl
 sta cSh
 sta cUl
 sta cUh
 eor #$ff
 sta cDl
 sta cDh
 sta cVl
 sta cVh
 sec
 lda #0
 sbc pxl
 sta dxl
 lda pxh
 adc #0
 eor #0
 ldx pxl
 beq @z0
 ldx pxh
 inx
 txa
 jmp @z1
@z0: lda pxh
@z1: sta pxh1
 sec
 lda #0
 sbc pyl
 sta dyl
 ldx pyh
 lda pyl
 beq @z2
 inx
@z2: stx pyh1
 ldy pang          ; 4-unit steps for panel seams
 ldx #0
 lda SINT+64,y
 bpl *+3
 dex
 stx stC+1
 asl
 rol stC+1
 asl
 rol stC+1
 sta stC
 ldx #0
 lda SINT,y
 bpl *+3
 dex
 stx stS+1
 asl
 rol stS+1
 asl
 rol stS+1
 sta stS
 jsr rotlo
 lda t2
 sta kzl
 lda t3
 sta kzh
 lda t4
 sta kxl
 lda t5
 sta kxh
 rts
; low bytes dxl,dyl rotated: z in t2/t3, x in t4/t5 (sign extended >>8)
rotlo:''')
def su(P,reg,out):
    emit(f' ldy {reg}\n sec\n lda ({P}Ul),y\n sbc ({P}Vl),y\n lda ({P}Uh),y\n sbc ({P}Vh),y\n sta {out}')
su('c','dxl','t2'); su('s','dyl','t0'); su('s','dxl','t4'); su('c','dyl','t1')
emit('''
 ldy #0
 lda t2
 bpl *+3
 dey
 sty t3
 ldy #0
 lda t0
 bpl *+3
 dey
 clc
 adc t2
 sta t2
 tya
 adc t3
 sta t3
 ldy #0
 lda t4
 bpl *+3
 dey
 sty t5
 ldy #0
 lda t1
 bpl *+3
 dey
 sty t0
 sec
 lda t4
 sbc t1
 sta t4
 lda t5
 sbc t0
 sta t5
 rts
; full 16bit dx,dy (relative) -> zl/zh, xl/xh
rotate:
 jsr rotlo
 lda dxh
 eor #$80
 tay''')
ss('c','zl'); emit(' sta zh'); ss('s','xl'); emit(' sta xh\n lda dyh\n eor #$80\n tay')
emit(''' sec
 lda (sSl),y
 sbc (sDl),y
 sta t0
 lda (sSh),y
 sbc (sDh),y
 sta t1
 clc
 lda zl
 adc t0
 sta zl
 lda zh
 adc t1
 sta zh
 clc
 lda zl
 adc t2
 sta zl
 lda zh
 adc t3
 sta zh
 sec
 lda (cSl),y
 sbc (cDl),y
 sta t0
 lda (cSh),y
 sbc (cDh),y
 sta t1
 sec
 lda xl
 sbc t0
 sta xl
 lda xh
 sbc t1
 sta xh
 clc
 lda xl
 adc t4
 sta xl
 lda xh
 adc t5
 sta xh
 rts''')
.endpy

; ---- perpendicular distance from point (mx,my) to wall X -> cl/ch (8.8 signed)
wdist:
 ldy wV0,x
 lda wAng,x
 beq @e
 cmp #64
 beq @n
 cmp #128
 beq @w
 cmp #192
 beq @s
 jmp wdiag
@e: sec
 lda #0
 sbc mxl
 sta cl
 lda vX,y
 sbc mxh
 sta ch
 rts
@n: sec
 lda #0
 sbc myl
 sta cl
 lda vY,y
 sbc myh
 sta ch
 rts
@w: lda mxl
 sta cl
 sec
 lda mxh
 sbc vX,y
 sta ch
 rts
@s: lda myl
 sta cl
 sec
 lda myh
 sbc vY,y
 sta ch
 rts
wdiag:
 sta t7
 sec
 lda #0
 sbc mxl
 sta t4
 lda vX,y
 sbc mxh
 sta t5
 sec
 lda #0
 sbc myl
 sta u0
 lda vY,y
 sbc myh
 sta u1
 ldy t7
 lda SINT+64,y
 jsr smul16
 lda t2
 sta cl
 lda t3
 sta ch
 lda u0
 sta t4
 lda u1
 sta t5
 ldy t7
 lda SINT,y
 jsr smul16
 clc
 lda cl
 adc t2
 sta cl
 lda ch
 adc t3
 sta ch
 rts
; t4/t5 signed 8.8 * A signed /128 -> t2/t3
smul16:
 ldy t4
 sty rl
 ldy t5
 bmi @neg
 sty rh
 jmp mulR
@neg:
 pha
 sec
 lda #0
 sbc t4
 sta rl
 lda #0
 sbc t5
 sta rh
 pla
 jsr mulR
 sec
 lda #0
 sbc t2
 sta t2
 lda #0
 sbc t3
 sta t3
 rts

; two-player views: move a projected point (A = x, t6 = column) into its half of the screen
shift: ldy who
 bne @r
 pha
 sec
 lda t6
 sbc #8
 bcs *+4
 lda #0
 sta t6
 pla
 sec
 sbc #64
 bcs *+4
 lda #255
 rts
@r: pha
 lda t6
 clc
 adc #8
 cmp #32
 bcc *+4
 lda #32
 sta t6
 pla
 clc
 adc #64
 bcc *+4
 lda #0
 rts

; ================================================================ world drawing
drawworld:
 inc stamp
 bne @k
 ldx #0
 txa
@clr: sta vSt,x
 inx
 bne @clr
 ldx #63
@cl2: sta sSeen,x
 dex
 bpl @cl2
 inc stamp
@k:
 lda pxl
 sta mxl
 lda pxh
 sta mxh
 lda pyl
 sta myl
 lda pyh
 sta myh
 jsr settrig
 lda #0
 sta qsp
 lda vw0
 sta w0
 lda vw1
 sta w1
 lda psec
 sta cursec
@sector:
 ldy cursec
 lda stamp
 sta sSeen,y
 lda sSt,y
 sta wi
 lda sSt+1,y
 sta wend
@wall:
 ldy wi
 ldx wV0,y
 lda cursec        ; cheap back-face cull for axis walls before any maths
 cmp psec
 beq @vis
 lda wAng,y
 beq @ce
 cmp #64
 beq @cn
 cmp #128
 beq @cw
 cmp #192
 bne @vis
 lda pyh
 cmp vY,x
 bcc @next
 bcs @vis
@cw: lda pxh
 cmp vX,x
 bcc @next
 bcs @vis
@ce: lda pxh
 cmp vX,x
 bcs @next
 bcc @vis
@cn: lda pyh
 cmp vY,x
 bcs @next
@vis:
 jsr xform
 ldy vFl,x
 bne @lf
 lda vCol,x
 jmp @l1
@lf: cpy #2
 beq @next
 lda #0
@l1: cmp w0
 bcs @l2
 lda w0
@l2: sta cL
 cmp w1
 bcs @next
 sty t6
 ldy wi
 ldx wV1,y
 lda stamp
 cmp vSt,x
 beq @r0
 lda t6
 pha
 jsr xform
 pla
 sta t6
@r0:
 ldy vFl,x
 bne @rf
 lda vCol,x
 jmp @r1
@rf: cpy #1
 beq @next
 cpy #3
 bne @r3
 cpy t6
 beq @next
@r3: lda #32
@r1: cmp w1
 bcc @r2
 lda w1
@r2: sta cR
 lda cL
 cmp cR
 bcs @next
 tya
 ora t6
 sta t6           ; clip state (3 = something behind)
 ldx wi
 lda wTy,x
 cmp #1
 bne @solid
 lda cursec
 cmp psec
 beq @push
 lda t6
 cmp #3
 bne @push
 jsr wdist
 lda ch
 bmi @next
@push:
 ldy qsp
 cpy #19
 bcs @next
 ldx wi
 lda wNb,x
 sta stkS,y
 lda cL
 sta stk0,y
 lda cR
 sta stk1,y
 inc qsp
 jmp @next
@solid:
 jsr wdist
 lda ch
 bmi @next
 jsr drawwall
@next:
 inc wi
 lda wi
 cmp wend
 bne @wall
 dec qsp
 bmi @end
 ldy qsp
 lda stkS,y
 sta cursec
 lda stk0,y
 sta w0
 lda stk1,y
 sta w1
 jmp @sector
@end: rts

bank2end:

.org $A000
S_L: .bin S_L
S_H: .bin S_H
D_L: .bin D_L
D_H: .bin D_H
U_L: .bin U_L
U_H: .bin U_H
V_L: .bin V_L
V_H: .bin V_H
LOGL: .bin LOGL
LOGH: .bin LOGH
RECL: .bin RECL
RECH: .bin RECH
EXPT: .bin EXPT
SINT: .bin SINT
CLST: .bin CLST
SHL3: .bin SHL3
SHR5: .bin SHR5
T0T: .bin T0
T1T: .bin T1
T2T: .bin T2
FIT: .bin FI
SIZEOF: .bin SIZEOF
ATANT: .bin ATANT

; ---- solid wall wi, columns cL..cR, distance cl/ch
drawwall:
 lsr ch
 ror cl
 lda ch
 bne @cok
 lda cl
 cmp #66
 bcs @cok
 lda #66
 sta cl
@cok:
.py
idx16('ch','cl')
.endpy
 clc
 adc #>RECL
 sta pA+1
 adc #8
 sta pB+1
 lda (pA),y
 sta rl
 lda (pB),y
 sta rh
 ldx wi
 sec
 lda wAng,x
 sbc pang
 sta mm
 tay
 lda SINT+64,y
 jsr mulR
 lda t2
 sta hl
 lda t3
 sta hh
 sec
 lda #0
 sbc mm
 tay
 lda SINT,y
 jsr mulR
; slope = t/16
 lda t3
 cmp #$80
 ror
 ror t2
 cmp #$80
 ror
 ror t2
 cmp #$80
 ror
 ror t2
 cmp #$80
 ror
 ror t2
 sta sh
 lda t2
 sta sl
; slope class
 sta t0
 lda sh
 asl t0
 rol
 asl t0
 rol
 tay
 lda CLST,y
 sta idxb
 lsr
 lsr
 lsr
 tay
 lda KTAB,y
 sta kk
 ldx wi
 lda wSh,x
 beq @o0
 lda idxb
 clc
 adc #72
 sta idxb
@o0:
; material fills
 lda wTy,x
 beq @plain
 cmp #5            ; a secret door looks like the wall it is cut in
 beq @plain
 cmp #3
 beq @lock
 cmp #4
 beq @exit
 lda #T_DOOR
 bne @mat
@lock: lda #T_LOCK
 bne @mat
@exit: lda #T_EXIT
@mat:
 sta wfN
 clc
 adc #1
 sta wfM
 lda #T_DOOR+2
 sta wfF
 bne @go
@plain:
 lda wFt,x
 clc
 adc #T_FILL
 sta wfN
 adc #2
 sta wfM
 adc #2
 sta wfF
@go:
; start height: hh + slope*(cL-16) - slope/2   (loop adds slope first)
 sec
 lda cL
 sbc cctr
 eor #$80
 sta pUl
 sta pUh
 eor #$ff
 sta pVl
 sta pVh
 ldy sl
 sec
 lda (pUl),y
 sbc (pVl),y
 tax
 lda (pUh),y
 sbc (pVh),y
 sta t1
 ldy sh
 sec
 lda (pUl),y
 sbc (pVl),y
 clc
 adc t1
 sta t1
 txa
 clc
 adc hl
 sta hl
 lda t1
 adc hh
 sta hh
 lda sh
 cmp #$80
 ror
 sta t1
 lda sl
 ror
 sta t0
 sec
 lda hl
 sbc t0
 sta hl
 lda hh
 sbc t1
 sta hh
 ldx cL
colloop:
 clc
 lda hl
 adc sl
 sta hl
 tay
 lda hh
 adc sh
 sta hh
 cpy #$80
 rol
 bcs @big
 sta colHH,x
 eor #$ff
 sec
 adc kk
 bcc @full
 tay
 lda RPT,y
 sta colR,x
 clc
 adc jsel
 sta t0
 tya
 and #7
 ora idxb
 sta colY,x
 ldy t0
 lda FJ,y
 sta jv
 lda FJ+1,y
 sta jv+1
 ldy colY,x
 jmp (jv)
@big: lda #255
 sta colHH,x
@full:
 lda #0
 sta colR,x
 ldy jsel
 lda FJ+28,y
 sta jv
 lda FJ+29,y
 sta jv+1
 jmp (jv)
colnext:
 inx
 cpx cR
 bne colloop
 ldy wi               ; remember which columns are door leaves
 lda wTy,y
 cmp #2
 bcc @nm
 cmp #5
 beq @nm
 ldy dtyp
 bne *+5
 sta dtyp
 ldx cL
@mk: sta cDoor,x
 inx
 cpx cR
 bne @mk
@nm:
; ---------------- seams (panel lines at true wall positions)
 ldy wi
 ldx wV0,y
 lda vFl,x
 bne @s0
 lda vSx,x
 jsr seam
@s0:
 ldy wi
 lda wTy,y
 bne @sx
 lda ch            ; far walls carry no panel lines
 cmp #10
 bcs @sx
 lda wAng,y
 and #63
 bne @sx
 ldx wV0,y
 lda vZl,x
 sta zl
 lda vZh,x
 sta zh
 lda vXl,x
 sta xl
 lda vXh,x
 sta xh
; count = length/4 - 1
 ldx wi
 lda wAng,x
 and #64
 beq @vert
 ldy wV0,x
 lda vX,y
 ldy wV1,x
 sec
 sbc vX,y
 jmp @ln
@vert:
 ldy wV0,x
 lda vY,y
 ldy wV1,x
 sec
 sbc vY,y
@ln: bpl @lp
 eor #$ff
 clc
 adc #1
@lp: sec
 sbc #1
 lsr
 ldy ch              ; a close wall has a joint every 2 units, a far one every 4
 cpy #4
 bcc @cnt
 lsr
@cnt: tay
 beq @sx
 tya
 sta mcnt
 lda wAng,x
 asl
 rol
 rol
 and #3
 sta mm
 jsr seamdir
@sl:
 jsr stepseam
 lda zh
 bmi @sn
 cmp #10
 bcs @sn
 sec
 lda zl
 sbc #20
 lda zh
 sbc #0
 bcc @sn
 clc
 lda zl
 adc xl
 lda zh
 adc xh
 bmi @sn
 sec
 lda zl
 sbc xl
 lda zh
 sbc xh
 bmi @sx           ; past the right edge: the rest is too
 jsr project
 bit split
 bpl *+5
 jsr shift
 jsr seam
@sn: dec mcnt
 bne @sl
@sx: rts
; advance along the wall. direction: E wall runs -y, N wall +x, W wall +y, S wall -x
stepseam: clc
 lda zl
 adc wdz
 sta zl
 lda zh
 adc wdz+1
 sta zh
 clc
 lda xl
 adc wdx
 sta xl
 lda xh
 adc wdx+1
 sta xh
 rts
seamdir:             ; step of this wall: -S,+C / +C,+S / +S,-C / -C,-S for direction mm, halved close by
 lda mm
 and #1
 asl
 eor #2
 tax                 ; 2 = sine, 0 = cosine
 ldy #0
 jsr @one
 txa
 eor #2
 tax
 ldy #2
@one: lda stC,x
 sta t0
 lda stC+1,x
 sta t1
 lda mm
 cpy #0
 bne @xs
 cmp #0               ; z is negative for 0 and 3
 beq @ng
 cmp #3
 beq @ng
 bne @ps
@xs: cmp #2           ; x for 2 and 3
 bcc @ps
@ng: sec
 lda #0
 sbc t0
 sta t0
 lda #0
 sbc t1
 sta t1
@ps: lda ch
 cmp #4
 bcs @st
 lda t1
 cmp #$80
 ror t1
 ror t0
@st: lda t0
 sta wdz,y
 lda t1
 sta wdz+1,y
 rts
.wram wdz,2
.wram wdx,2
.ram stC,2
.ram stS,2
; ---- draw vertical seam at screen x = A inside current wall columns
seam:
 sta t0
 lsr
 lsr
 lsr
 cmp cL
 bcc @x
 cmp cR
 bcs @x
 tax
 lda colR,x
 beq @f
 lsr
 ldy colY,x
 clc
 adc FIT,y
@f: tay            ; first row' (row+3)
 lda colR,x
 cmp #20
 bcs @x
 cpy #13
 bcs @x
 lda t0
 lsr
 and #3
 sta t1
 stx t2
 ldx wi
 lda wSm,x
 clc
 adc t1
 adc #T_SEAM
 ldx t2
 cpy #3
 bcs @g
 ldy #3
@g: pha
 tya
 asl
 adc jsel
 tay
 lda SJ-6,y
 sta jv
 lda SJ-5,y
 sta jv+1
 lda colR,x
 lsr
 cmp #7
 pla
 bcc @near
 adc #7
@near:
 jmp (jv)
@x: rts

KTAB: .byte 104,103,102,100,99,103,102,100,99
.py
# column fill routines
def rowlv(r): return 0 if r<=3 else 1 if r<=6 else 2
for b in (0,1):
    B='BUF%d'%b
    for rp in range(15):
        full=rp==14
        emit(f'FC{b}_{rp}:')
        top=rp-3 if not full else 0
        lv=0 if full else rowlv(max(0,top))
        wf=('wfN','wfM','wfF')[lv]
        if top>0:
            emit(' lda #T_CEIL')
            for r in range(min(top,10)): emit(f' sta {B}+{r*32},x')
        last=None
        st=top
        if not full:
            for j,T in enumerate(('T0T','T1T','T2T')):
                r=top+j
                if 0<=r<10:
                    emit(f' lda {T},y\n bne *+4\n lda {wf}\n sta {B}+{r*32},x')
            st=top+3
        if max(st,0)<10:
            emit(f' lda {wf}')
            for r in range(max(st,0),10): emit(f' sta {B}+{r*32},x')
        emit(' jmp colnext')
    emit(f'SC{b}:')
    for r in range(10): emit(f'SC{b}_{r}: sta {B}+{r*32},x')
    emit(' rts')
emit('FJ: .word '+','.join(f'FC{b}_{r}' for b in(0,1) for r in range(15)))
emit('SJ: .word '+','.join(f'SC{b}_{min(r,9)}' for b in(0,1) for r in range(15)))
emit('RPT: .byte '+','.join(str(min(v>>3,13)*2) for v in range(112)))
.endpy

.incl system
