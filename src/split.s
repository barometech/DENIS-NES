; ================================================================ two players, side by side
; Both halves share one horizon, so the tile-bank zones and the mirrored lower half work for both.
; The player variables always describe "the current player"; swap exchanges them with the other one's.
.wram split          ; $80 = two players
.wram who            ; 0/1: whose variables are in place
.wram vw0
.wram vw1
.zp cctr             ; screen centre column of the view
.wram cshl           ; view offset in pixels, 16 bit
.wram cshh
.wram gslot
.wram gbase
.wram crx
.wram tintH
.wram tintP
.wram exall
.wram pp,20
.wram plx            ; index of the object that shows the other player
.zp pjoy
.zp pjoyn
.py
PV=['pxl','pxh','pyl','pyh','pang','psec','hp','ammo','hasscat','weapon','fireT','hurtT','pickT','bob','turnv','tgt','vel+0','vel+1','vel+2','vel+3']
emit('''swap: ldx #%d
@l: lda PVL,x
 sta ptr
 lda PVH,x
 sta ptr+1
 ldy #0
 lda (ptr),y
 pha
 lda pp,x
 sta (ptr),y
 pla
 sta pp,x
 dex
 bpl @l
 lda who
 eor #1
 sta who
 rts'''%(len(PV)-1))
emit('PVL: .byte '+','.join('<('+v+')' for v in PV)); emit('PVH: .byte '+','.join('>('+v+')' for v in PV))
emit(f'PHP=pp+{PV.index("hp")}\nPAMMO=pp+{PV.index("ammo")}\nPSCAT=pp+{PV.index("hasscat")}\nPWEAP=pp+{PV.index("weapon")}\nPPXL=pp+0')
.endpy
setview:              ; window for player `who`
 ldy who
 lda VW0,y
 sta vw0
 lda VW1,y
 sta vw1
 lda VC,y
 sta cctr
 lda VSL,y
 sta cshl
 lda VSH,y
 sta cshh
 lda VGS,y
 sta gslot
 lda VGB,y
 sta gbase
 rts
VW0: .byte 0,16
VW1: .byte 15,32
VC: .byte 8,24
VSL: .byte 192,64
VSH: .byte 255,0
VGS: .byte 2,5
VGB: .byte 0,192
oneview:              ; single player: whole screen
 lda #0
 sta vw0
 sta cshl
 sta cshh
 sta gbase
 sta who
 lda #32
 sta vw1
 lda #16
 sta cctr
 lda #2
 sta gslot
 lda #124
 sta crx
 rts
move1: lda hp          ; the current player moves, then their flash timers run
 beq @r
 jsr player
 lda exitf
 ora exall
 sta exall
@r: lda hurtT
 beq @p
 dec hurtT
 sta tintH
@p: lda pickT
 beq @q
 dec pickT
 sta tintP
@q: rts
picture2:
 lda #0
 sta exall
 sta tintH
 sta tintP
 lda joy
 sta pjoy
 lda joynew
 sta pjoyn
 jsr move1
 jsr swap
 lda joy2
 sta pjoy
 lda joynew2
 sta pjoyn
 lda #0
 sta joynew2
 jsr move1
 lda exall
 sta exitf
 lda #0
 sta oamp
 sta sprbank+3
 sta sprbank+4
 sta sprbank+5
 ldx #31
 lda #255
@c: sta colHH,x
 dex
 bpl @c
 lda curbuf
 lsr
 ror
 sta oamsel
 lda curbuf
 beq @b0
 lda #30
@b0: sta jsel
; whose view comes first alternates; the monsters act on what that player saw
 lda frames
 and #1
 cmp who
 beq *+5
 jsr swap
 jsr setview
 jsr drawworld
@tear: lda ready
 bne @tear
 lda #60
 jsr plus
 lda #188
 jsr plus
 jsr swap
 jsr setview
 jsr drawgun
 jsr swap
 jsr setview
 jsr drawgun
 jsr other
 jsr drawobjs
 jsr noother
 jsr things
 ldx vw0
 lda #255
@d: sta colHH,x
 inx
 cpx vw1
 bne @d
 jsr swap
 jsr setview
 jsr drawworld
 jsr other
 jsr drawobjs
 jsr noother
 lda who
 beq *+5
 jsr swap
 jsr oamclear
 jmp hud2
plus: ldx oamp         ; one more crosshair
 bit oamsel
 bmi @1
 sta OAM0+3,x
 lda #92
 sta OAM0,x
 lda #1
 sta OAM0+1,x
 lda #2
 sta OAM0+2,x
 bne @n
@1: sta OAM1+3,x
 lda #92
 sta OAM1,x
 lda #1
 sta OAM1+1,x
 lda #2
 sta OAM1+2,x
@n: txa
 clc
 adc #4
 beq @r
 sta oamp
@r: rts
; the other player is an ordinary object while this view is drawn
other: ldx plx
 lda #PLAYER
 sta oTy,x
 lda pp+0
 sta oXl,x
 lda pp+1
 sta oXh,x
 lda pp+2
 sta oYl,x
 lda pp+3
 sta oYh,x
 lda pp+5
 sta oSec,x
 lda PHP
 beq @dead
 lda pp+10             ; firing?
 cmp #3
 lda #4
 bcs @f
 lda pp+13             ; walking?
 lsr
 and #3
@f: sta oFrame,x
 rts
@dead: lda #11
 bne @f
noother: ldx plx
 lda #255
 sta oTy,x
 rts
hud2:
 ldx #2
 lda hp
 jsr big3
 ldx #9
 lda ammo
 jsr big2
 ldx #18
 lda PHP
 jsr big3
 ldx #25
 lda PAMMO
 jsr big2
 lda haskey
 beq @nk
 lda #71
@nk: sta hudbuf+46
 lda msgT
 beq @r
 dec msgT
 bne @r
 lda #7
 jmp setmsg
@r: rts
.wram saveP,3
