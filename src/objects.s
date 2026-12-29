; ================================================================ objects
; project all objects in seen sectors, build near-first list
.ram nlist
.wram curfr
.zp linew           ; sprites a line already promised to the monsters drawn so far
.zp okey
.zp sCmp
.wram oHold,48       ; no room left on the line: this one waits its turn instead of closing in
.wram tryn
.wram tryend
drawobjs: jsr projall
 jmp drawlist
projall:            ; who is in view, near to far; touches no sprite, so it can run while the last picture is still up
 lda #0
 sta nlist
 sta linew
 sta tgt
 lda #255
 sta tgt
 ldx #0
@o:
 lda #0
 sta oVis,x
 sta oHold,x
 lda oTy,x
 cmp #255
 beq @n
 ldy oSec,x
 lda sSeen,y
 cmp stamp
 bne @n
 jsr projobj
@n: inx
 cpx nO
 bne @o
 rts
drawlist:
 lda nlist
 beq @done
; draw near to far (alternate direction for equal sprite pressure)
 ldy nlist            ; somebody at the horizon? keep one bank slot for the shared horizon picture
@h: lda lsth-1,y
 cmp #137
 bcs @h1
 cmp #128
 bcs @h2
@h1: dey
 bne @h
 beq @h3
@h2: lda #SPECK
 sta sprbank+5
@h3: jsr aimfirst
 ldy #0
@d: tya
 pha
 ldx lsti,y
 jsr drawobj
 pla
 tay
 iny
 cpy nlist
 bne @d
@done: rts

; the picture unit carries 8 sprites a line. Each living monster books its width; when the line is
; full the next one is drawn up to two sizes smaller and told to keep its distance
fitline: ldy #2
 sty t1
@t: lda t0
 asl
 asl
 sta t3
 lda oKd,x
 cmp #4
 bcc *+4
 lda #3              ; zombie, sergeant 0-1, spider 2, worm and bosses 3
 ora t3
 tay
 lda WIDE,y
 clc
 adc linew
 cmp #9
 bcc @ok
 ldy linew
 beq @ok
 pha
 lda #1
 sta oHold,x
 pla
 ldy t1
 beq @ok
 ldy t0
 cpy #7
 bcs @ok
 inc t0
 dec t1
 bpl @t
@ok: sta linew
 rts
WIDE: .bin WIDE

; the living monster under the crosshair is sent first: whatever 8 sprites a line cannot carry
; is then cut from its neighbours, never from the one being aimed at
aimfirst: ldy #0
@f: ldx lsti,y
 lda oTy,x
 cmp #NE
 bcs @n
 lda oSt,x
 cmp #4
 bcs @n
 lda oDir2,x
 bne @n
 lda oSx,x
 cmp #112
 bcc @n
 cmp #145
 bcc @hit
@n: iny
 cpy nlist
 bcc @f
@r: rts
@hit: cpy #0
 beq @r
@m: lda lsti-1,y
 sta lsti,y
 dey
 bne @m
 stx lsti
 rts

projobj:
 stx oi
 sec
 lda oXl,x
 sbc pxl
 sta dxl
 lda oXh,x
 sbc pxh
 sta dxh
 sec
 lda oYl,x
 sbc pyl
 sta dyl
 lda oYh,x
 sbc pyh
 sta dyh
; cheap rejects before the multiplies: wrong quadrant = behind, far-off items are specks
 ldy pang
 lda dxh
 eor QCOS,y
 bpl @front
 lda dyh
 eor QSIN,y
 bpl @front
@rej: rts
; coarse view cone on whole units (an eighth of the cost): most of the level's objects end here
@front: lda dxh
 eor #$80
 tay
 sec
 lda (cSl),y
 sbc (cDl),y
 lda (cSh),y
 sbc (cDh),y
 sta t0
 sec
 lda (sSl),y
 sbc (sDl),y
 lda (sSh),y
 sbc (sDh),y
 sta t1
 lda dyh
 eor #$80
 tay
 sec
 lda (sSl),y
 sbc (sDl),y
 lda (sSh),y
 sbc (sDh),y
 clc
 adc t0
 clc
 adc #2               ; both products are rounded down
 bmi @rej
 sta t2
 ldy #47              ; monsters show to 90 units, what lies on the floor to 46
 lda oTy,x
 cmp #PROJ
 bcs @lim
 cmp #NE
 bcs @near
 lda oSt,x
 cmp #4
 bcc @lim
@near: ldy #25
@lim: cpy t2
 bcc @rej
 lda dyh
 eor #$80
 tay
 sec
 lda (cSl),y
 sbc (cDl),y
 lda (cSh),y
 sbc (cDh),y
 sta t3
 sec
 lda t1
 sbc t3
 bpl *+7
 eor #$ff
 clc
 adc #1
 sec
 sbc t2
 bcc @full
 cmp #4
 bcs @rej
@full: jsr rotate
 lda zh
 bmi @no
 bne @z
 lda zl
 cmp #128
 bcc @no
@z:
 jsr logz
; hh = 128/z' : EXP[lz - log(256)+128]
 lda lzl
 sta t2
 lda lzh
 sec
 sbc #8
 bcs @far
 lda #127
 jmp @hh
@far: clc
 adc #>EXPT
 adc #1
 sta pA+1
 ldy lzl
 lda (pA),y
 cmp #127
 bcc @hh
 lda #127
@hh:
 ldx oi
 sta oHH,x
 cmp #3
 bcc @no
 jsr logx
 lda #0
 bcs @o
 sec
 lda lzl
 sbc t2
 tay
 lda lzh
 sbc t3
 bpl @dp
 cmp #$ff
 bne @no
 cpy #128
 bcc @no
 lda #$ff
 bne @pg
@dp: cmp #8
 bcc @pg
 lda #0
 beq @o
@pg: clc
 adc #>EXPT
 clc                ; the table starts one page before log 0; the carry of page $ff must not count
 adc #1
 sta pA+1
 lda (pA),y
@o:
 sta t4
 ldx oi
 bit xh
 bmi @neg
 clc
 adc #128
 sta oSx,x
 lda #0
 adc #0
 jmp @sx
@neg: sec
 lda #128
 sbc t4
 sta oSx,x
 lda #0
 sbc #0
@sx: sta oDir2,x
 lda #1
 sta oVis,x
; insertion into list by key = hh (descending); living monsters and shots add 128, so corpses and
; pick-ups come last and are the first to be left out
 ldy oTy,x
 cpy #NE
 bcs @kn
 lda oSt,x
 cmp #4
 bcc @kl
@kn: cpy #PROJ
 lda oHH,x
 bcs @kl
 cmp #6              ; corpses and pick-ups that small are not worth the time
 bcs @ks
 jmp @no
@kl: lda oHH,x
 ora #128
@ks: sta okey
 ldy nlist
 cpy #7
 bcc @ins
 lda okey
 cmp lsth+6
 bcc @no
 beq @no
 dey
 sty nlist
@ins:
 cpy #0
 beq @put
 lda okey
 cmp lsth-1,y
 bcc @put
 lda lsth-1,y
 sta lsth,y
 lda lsti-1,y
 sta lsti,y
 dey
 jmp @ins
@put:
 lda okey
 sta lsth,y
 txa
 sta lsti,y
 inc nlist
@no: ldx oi
 rts
.wram oDir2,48

; ---- draw object X as metasprite (packed sprite list in its own PRG bank at $A000)
.ram sHH
.ram sPal
.ram sBase
.ram sXl
.ram sAny
.ram sN
.zp sBl
.zp sBh
.zp sFt
; Y = kind, A = frame, t0 = size -> ptr = list, A = CHR bank ; leaves the list bank mapped
metaptr:
 sty t1
 tay
 lda F14,y
 clc
 adc t0
 adc t0
 ldy t1
 clc
 adc KPL,y
 sta ptr2
 lda KPH,y
 adc #0
 sta ptr2+1
 lda KPB,y
 sta PA
 ldy #0
 lda (ptr2),y
 sta ptr
 iny
 lda (ptr2),y
 sta ptr+1
 iny
 lda (ptr),y      ; dummy, keeps timing even
 ldy #1
 lda (ptr),y
 sta sN
 dey
 lda (ptr),y
 rts
F14: .byte 0,18,36,54,72,90,108,126,144,162,180,198     ; 9 sizes, 2 bytes each
drawobj:
 stx oi
 lda oHH,x
 sta sHH
 tay
 lda SIZEOF,y
 sta t0
 cpy #24            ; far away a wall and what stands before it round to the same height
 bcs *+4
 iny
 iny
 sty sCmp
 ldy oTy,x
 lda OPAL,y
 sta sPal
 cpy #NE
 bcs @item
 lda oSt,x
 cmp #4
 bcs @wd
 jsr fitline
@wd: ldy oKd,x
 cpy #4
 bcc @k
 lda BPAL-4,y
 sta sPal
@k: lda oFrame,x
 sta curfr
 ldy #0
 cmp #7
 lda #7
 bcc @al
 ldy #7
 lda #12
@al: sty tryn
 sta tryend
 ldy oKd,x
@go1st: lda curfr
 jmp @go
@item: cpy #PLAYER
 bne @it
 lda #2
 sta sPal
 lda #12             ; no borrowed poses for the other player
 sta tryn
 sta tryend
 lda oFrame,x
 ldy #9
 bne @go
@it: tya
 sec
 sbc #NE
 ldy #7
 cmp #SIGN-NE
 bne @go
 lda vcount            ; neon: yellow and red take turns
 lsr
 lsr
 lsr
 and #1
 ora #2
 sta sPal
 lda #SIGN-NE
@go: jsr metaptr
 tay
 beq @slot0
 cmp sprbank+3
 beq @b1
 cmp sprbank+4
 beq @b2
 cmp sprbank+5
 beq @b3
 ldx sprbank+3
 beq @n1
 ldx sprbank+4
 beq @n2
 ldx sprbank+5
 beq @n3
 lda tryn         ; all three slots taken: borrow a pose whose picture is already loaded
 cmp tryend
 bcc @pose
 lda t0            ; no luck: the next smaller picture will do
 cmp #8
 bcs @lost
 inc t0
 lda tryend
 and #8
 beq *+4
 lda #7
 sta tryn
@pose: inc tryn
 sta curfr
 ldx oi
 ldy oKd,x
 jmp @go1st
@lost: lda #$81
 sta PA
 rts
@n1: sta sprbank+3
@b1: lda #64
 bne @sb
@n2: sta sprbank+4
@b2: lda #128
 bne @sb
@n3: sta sprbank+5
@b3: lda #192
 bne @sb
@slot0: lda #0
@sb: sta sBase
 ldx oi
; foot line = 96+hh (clamped), projectiles float
 ldy oTy,x
 cpy #PROJ
 bcc @gr
 lda sHH            ; a shot flies a little below eye level
 lsr
 lsr
 lsr
 clc
 adc #104
 bne @ft
@gr: lda sHH
 cmp #72
 bcc @f1
 lda #72
@f1: clc
 adc #95
@ft: sta sFt
 sec
 lda oSx,x
 sbc #64
 sta sBl
 lda oDir2,x
 sbc #0
 sta sBh
 clc
 lda sBl
 adc cshl
 sta sBl
 lda sBh
 adc cshh
 sta sBh
 lda #0
 sta sAny
 ldy #2
 ldx oamp
 bit oamsel
 bmi @go1
.py
for b,O in ((0,'OAM0'),(1,'OAM1')):
    if b: emit('@go1:')
    emit(f"""@l{b}: lda (ptr),y
 iny
 clc
 adc sBl
 sta sXl
 lda sBh
 adc #0
 bne @s2{b}
 lda sXl
 cmp #252
 bcs @s2{b}
 adc #4
 lsr
 lsr
 lsr
 stx t3
 tax
 lda colHH,x
 ldx t3
 cmp sCmp
 bcs @s2{b}
 lda sFt
 clc
 adc (ptr),y
 cmp #170
 bcs @s2{b}
 sta {O},x
 inc sAny
 iny
 lda (ptr),y
 ora sBase
 sta {O}+1,x
 lda sPal
 sta {O}+2,x
 lda sXl
 sta {O}+3,x
 iny
 inx
 inx
 inx
 inx
 beq @full{b}
 dec sN
 bne @l{b}
 beq @end
@full{b}: ldx #252
 bne @end
@s2{b}: iny
 iny
 dec sN
 bne @l{b}""")
    if not b: emit(' jmp @end')
.endpy
@end:
 stx oamp
 lda #$81
 sta PA
; visible & aim target
 ldx oi
 lda sAny
 beq @hid
 jsr shade
 lda #2
 sta oVis,x
 lda oTy,x
 cmp #NE
 bcs @hid
 lda oSt,x
 cmp #4
 bcs @hid
 lda tgt
 cmp #255
 bne @hid
; |sx-128| < hh*3/8+4
 lda oDir2,x
 bne @hid
 lda sHH
 lsr
 lsr
 sta t0
 lsr
 clc
 adc t0
 adc #4
 sta t0
 sec
 lda oSx,x
 sbc #128
 bcs @ap
 eor #$ff
 adc #1
@ap: cmp t0
 bcs @hid
 stx tgt
@hid: rts
.wram oFrame,48
; a living monster hides what stands right behind it: raise the wall height of the columns its
; body fills, so farther sprites there are never sent (they would only eat into 8 a line)
shade: lda oTy,x
 cmp #NE
 bcs @r
 lda oSt,x
 cmp #4
 bcs @r
 lda oDir2,x
 bne @r
 lda sHH
 lsr
 lsr
 sta t0            ; half width of the solid body
 lda oSx,x
 clc
 adc cshl
 tay
 sec
 sbc t0
 bcs *+4
 lda #0
 clc
 adc #7
 bcc *+4
 lda #255
 lsr
 lsr
 lsr
 sta t1
 tya
 clc
 adc t0
 bcc *+4
 lda #255
 lsr
 lsr
 lsr
 sta t2            ; columns t1 .. t2-1 lie wholly inside
 ldy t1
@l: cpy t2
 bcs @r
 lda colHH,y
 cmp sHH
 bcs @k
 lda sHH
 sta colHH,y
@k: iny
 bne @l
@r: rts
.py
import math
emit('QCOS: .byte '+','.join(str(0 if math.cos(i*math.pi/128)>=-1e-9 else 128) for i in range(256)))
emit('QSIN: .byte '+','.join(str(0 if math.sin(i*math.pi/128)>=-1e-9 else 128) for i in range(256)))
.endpy
OPAL: .byte 0,1,2,3,0,1,2,2,0,2,2,2
BPAL: .byte 2,3,1,0,0,3,1

