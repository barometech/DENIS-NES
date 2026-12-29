; ================================================================ bank 0, runs at $A000: screens, cutscenes, level loading
.org $A000
 jmp boot
 jmp nextpart
 jmp dead
; ================================================================ power on
boot:
 ldx #$40
 stx $4017
 ldx #$ff
 txs
 inx
 stx $2000
 stx $2001
 stx $4010
 stx ICTL
@v1: bit $2002
 bpl @v1
 txa
@c: sta $00,x
 sta $100,x
 sta $200,x
 sta $300,x
 sta $400,x
 sta $500,x
 sta $600,x
 sta $700,x
 inx
 bne @c
@v2: bit $2002
 bpl @v2
 lda #2             ; cartridge RAM writable
 sta $5102
 lda #1
 sta $5103
 lda #0
 sta $5113
 sta $5130
 lda #3
 sta $5101
 lda #2
 sta $5104
 lda #$44           ; two pictures side by side
 sta $5105
 lda #$82
 sta P8
 lda #$fe
 sta PC
 ldy #$60
 sty ptr+1
 lda #0
 tay
@w: sta (ptr),y
 iny
 bne @w
 inc ptr+1
 bpl @w
.py
for p in 'cs':
    for t in 'SDUV':
        for h in 'lh': emit(f' lda #>{t}_{h.upper()}\n sta {p}{t}{h}+1')
for t in 'UV':
    for h in 'lh': emit(f' lda #>{t}_{h.upper()}\n sta p{t}{h}+1')
.endpy
 lda #$5a
 sta rnd
 sta rnd+1
 lda #$0f
 sta $4015
 lda #$08
 sta $4001
 sta $4005
 lda #$08
 sta $400F
 lda #255
 sta msng
 sta cursong
 lda #SGSIL           ; silence until the title asks for its theme
 jsr song
; ================================================================ the course of the game
title:
 ldx #$ff
 txs
 lda #0
 sta skip
 sta level
 lda #SC_TITLE
 jsr scene
 lda #0
 sta skip
 ldx #SQ_INTRO
 jsr sequence
newgame:
 lda #100
 sta hp
 sta PHP
 lda #40
 sta ammo
 sta PAMMO
 lda #0
 sta hasscat
 sta PSCAT
 sta weapon
nextlevel:
 jsr hpfloor          ; no part begins with less than a second try would give
 sta saveW
 lda ammo
 sta saveW+1
 lda hasscat
 sta saveW+2
 lda PHP
 sta saveP
 lda PAMMO
 sta saveP+1
 lda PSCAT
 sta saveP+2
retry:
 lda #0
 sta skip
 ldx level
 lda SGL,x
 jsr song
 ldx level
 lda STG,x
 bmi @side
 sta fpsn
 jsr loadlevel
 jsr startvid
 jmp gogame
@side: and #$7f
 clc
 adc #SIDEDAT
 jsr goside
 lda hp
 bne nextpart
 jmp dead
nextpart:
 inc level
 ldx level
 cpx #NLEVEL
 beq win
 lda SQL,x
 tax
 jsr sequence
 jmp nextlevel
win: ldx #SQ_END
 jsr sequence
 jmp title
sequence: lda SEQ,x    ; scenes until 255
 cmp #255
 beq @r
 stx seqx
 jsr scene
 ldx seqx
 inx
 bne sequence
@r: lda #0
 sta skip
 rts
dead:
 lda saveW
 cmp #50
 bcs @h
 lda #50
@h: sta hp
 lda saveW+1
 cmp #20
 bcs @a
 lda #20
@a: sta ammo
 lda saveW+2
 sta hasscat
 lda #0
 sta weapon
 sta skip
 lda #SC_DEAD
 jsr scene
 jmp retry
; ================================================================ level loading
loadlevel:         ; A = level
 tay
 lda LVB,y
 sta P8
 lda LVL,y
 sta ptr
 lda LVH,y
 sta ptr+1
 ldy #7
@h: lda (ptr),y
 sta hdr,y
 dey
 bpl @h
 lda #8
 jsr adv
.py
def cp(dst,n): emit(f' lda #<{dst}\n sta ptr2\n lda #>{dst}\n sta ptr2+1\n lda {n}\n jsr copyn')
for d in('dVt','dTx','dTy'): cp(d,'#10')
for d in('vX','vY'): cp(d,'hdr')
for d in('wV0','wV1','wTy','wNb','wAng','wSh','wDr','wFt','wSm'): cp(d,'hdr+1')
for d in('sSt','sEx'): cp(d,'hdr+2')
for d in('oTy','oXh','oYh','oSec'): cp(d,'hdr+3')
.endpy
 lda hdr+1
 sta nW
 lda hdr+3
 sta projbase
 tax
 clc
 adc #NPROJ
 sta nO
 lda #255
@p: sta oTy,x
 inx
 cpx nO
 bne @p
 lda #0
 sta foes
 sta kills
 sta bosses
 sta endT
 ldx #9
@dz: sta dOn,x
 dex
 bpl @dz
 ldx #0
@o: lda #0
 sta oSt,x
 sta oTm,x
 sta oVis,x
 sta oFrame,x
 sta oVx,x
 sta oVy,x
 sta oHp,x
 lda #128
 sta oXl,x
 sta oYl,x
 ldy oTy,x
 cpy #NE
 bcs @x
 tya
 cpy #4
 bcc @kd
 inc bosses
 clc
 ldy fpsn
 adc BOSSK,y
 tay
@kd: tya
 sta oKd,x
 lda EHP,y
 sta oHp,x
 inc foes
@x: inx
 cpx nO
 bne @o
 lda hdr+4
 sta pxh
 lda hdr+5
 sta pyh
 lda #128
 sta pxl
 sta pyl
 lda hdr+6
 sta pang
 lda hdr+7
 sta psec
 lda #0
 sta haskey
 sta exitf
 sta fireT
 sta hurtT
 sta pickT
 sta noise
 sta turnv
 sta vel
 sta vel+1
 sta vel+2
 sta vel+3
 sta tacc
 sta pjoyn
 lda #3
 sta dt
 lda #0
 lda #255
 sta tgt
 lda #$82          ; gameplay bank in at $8000
 sta P8
 lda #5
 jmp setmsg
EHP: .byte 4,6,10,14,48,60,80,0,0,85,100
.ram hdr,8
adv: clc
 adc ptr
 sta ptr
 bcc @r
 inc ptr+1
@r: rts
copyn: sta t0
 ldy #0
@l: lda (ptr),y
 sta (ptr2),y
 iny
 cpy t0
 bne @l
 lda t0
 jmp adv

unrle: ldy #0        ; n,byte = run ; $80+n,bytes = literal ; 0 = end
@n: lda (ptr),y
 beq @r
 bmi @lit
 tax
 iny
 bne *+4
 inc ptr+1
 lda (ptr),y
@s: sta $2007
 dex
 bne @s
@nx: iny
 bne @n
 inc ptr+1
 bne @n
@lit: and #$7f
 tax
@l: iny
 bne *+4
 inc ptr+1
 lda (ptr),y
 sta $2007
 dex
 bne @l
 beq @nx
@r: rts
setpal: sta ptr
 stx ptr+1
 lda #$3f
 sta $2006
 ldy #0
 sty $2006
@p: lda (ptr),y
 sta $2007
 iny
 cpy #32
 bne @p
 rts

; ================================================================ in-game video start
gamevideo:
 lda #$44
 sta $5105
 lda #0
 sta $2001
 sta $2000
 sta ready
 sta upst
 sta shownt
 sta curbuf
 sta upbuf
 sta hudrow
 lda #$20
 jsr nametab
 lda #$24
 jsr nametab
 lda fpsn
 asl
 asl
 asl
 asl
 asl
 clc
 adc #<PALG
 php
 ldx #>PALG
 plp
 bcc @np
 inx
@np: jsr setpal
 lda level            ; base colours and plain attributes for both picture buffers
 asl
 asl
 asl
 asl
 asl
 tay
 ldx #0
@pb: lda PALG,y
 sta pbase,x
 sta pbuf,x
 iny
 inx
 cpx #16
 bne @pb
 ldx #47
@ab: lda ABINI,x
 sta ab,x
 sta ab+48,x
 dex
 bpl @ab
 ldx #31
 lda #0
@cd: sta cDoor,x
 dex
 bpl @cd
 sta dtyp
 sta dshow
 sta dprev
 sta dprev+1
 sta flash
 sta bT
 ldx #0            ; clear both view buffers and sprites
@z: lda #0
 sta BUF0,x
 sta BUF0+$40,x
 sta BUF1,x
 sta BUF1+$40,x
 lda #$f8
 sta OAM0,x
 sta OAM1,x
 inx
 bne @z
 lda #>OAM0
 sta dispoam
 lda #SPRBANK
 sta dbank
 lda #$1e
 sta ppumask
 bit $2002
@v: bit $2002
 bpl @v
 jsr videoon
 lda vcount
 sta lastv
 lda #0
 sta maxv
 sta joynew
 lda #$ff             ; whatever is held down while the level opens is not a fresh press
 sta joy
 cli
 rts
nametab: sta $2006
 lda #0
 sta $2006
 lda #<NTG
 sta ptr
 lda #>NTG
 sta ptr+1
 jmp unrle

; ================================================================ cutscenes
; A = scene. Fades in, types the text, animates up to 4 actors, waits for a button, fades out.
; SELECT sets skip: the rest of the sequence is passed over.
scene:
 tay
 lda skip
 beq *+3
 rts
 sei
 lda #0             ; interrupt off
 sta ICTL
 sta $2001
 sta $2000
 sta $5104
 lda #<nmi0
 sta nvec
 lda #>nmi0
 sta nvec+1
 lda #<irq0
 sta ivec
 lda #>irq0
 sta ivec+1
 lda #$82
 sta gbank
 lda SCNL,y
 sta ptr
 lda SCNH,y
 sta ptr+1
 lda SCNB,y
 sta P8
 lda #<REC
 sta sp
 lda #>REC
 sta sp+1
 ldy #63            ; the record, its palette and its words move to RAM: other banks are needed meanwhile
@c1: lda (ptr),y
 sta REC,y
 dey
 bpl @c1
 lda REC+12
 sta ptr
 lda REC+13
 sta ptr+1
 ldy #15
@c2: lda (ptr),y
 sta CPAL,y
 dey
 bpl @c2
 lda REC+14
 sta ptr
 lda REC+15
 sta ptr+1
 ldy #0
@c3: lda (ptr),y
 sta CTX,y
 iny
 bne @c3
 lda #<CTX
 sta txt
 lda #>CTX
 sta txt+1
 bit $2002
 lda #$24           ; three pictures side by side: two in the console, one in the cartridge
 sta $5105
 lda #0
 sta an
@ph: lda an
 asl
 tax
 lda REC+16,x
 sta ptr
 lda REC+17,x
 sta ptr+1
 txa
 asl
 clc
 adc #$20
 sta $2006
 lda #0
 sta $2006
 jsr unrle
 inc an
 lda an
 cmp REC+5
 bne @ph
 ldx #0
 txa
@z: sta fade,x        ; everything from fade to zoomy
 inx
 cpx #zoomy+1-fade
 bne @z
 sta joynew
 sta pmode
 lda REC+2
 sta fbase
 lda REC+3
 sta voice
 lda REC+4
 sta sflag
 lda REC+10
 lsr
 bcc @nz
 ldx #8
 stx zoomy
@nz: and #4            ; hard cut
 beq @nc
 lda #8
 sta fade
@nc: lda REC+6
 sta anit
 lda REC+11
 cmp #255
 bne *+4
 lda #SGSIL
 jsr song
 lda REC
 sta $5130
 ldx REC+1
 stx BGB
 inx
 stx BGB+1
 inx
 stx BGB+2
 inx
 stx BGB+3
 stx scb
 lda #0
 sta $5130
 jsr preload
 jsr nexttext
 lda #0
 sta nmif
 lda #$a0
 sta $2000
 jsr waitv
 jsr palfade
 lda #$1e
 sta scmask
sloop:
 jsr waitv
 lda #>OAM0
 sta $4014
; sprite banks
 ldx #3
@b: lda abank,x
 sta SPB,x
 dex
 bpl @b
 lda REC             ; before the first line the chip shows whichever set was written last: make that the background
 sta $5130
 lda scb
 sta BGB+3
 lda #0
 sta $5130
; one job a frame: fade step, flash or letter
 lda fade
 cmp #8
 beq @typ
 lda sclk
 lsr
 bcc @scr
 inc fade
 jsr palfade
 jmp @scr
@typ: ldx fclk
 inx
 beq *+5
 stx fclk
 dex
 cpx REC+8
 bcs @ty
 txa
 and #7
 bne @w4
 lda #$30            ; all white for four frames
 ldx #$3f
 stx $2006
 ldx #0
 stx $2006
 ldx #16
@wh: sta $2007
 dex
 bne @wh
 beq @scr
@w4: cmp #4
 bne @scr
 jsr palfade
 jmp @scr
@ty: jsr typer
@scr: ldx phase
 lda PHV,x
 sta $5105
 lda #0
 sta $2006
 sta $2006
 ldx fclk             ; the shake
 beq @sx
 cpx REC+9
 bcs @sx
 txa
 and #3
 tay
 lda SHK,y
@sx: sta $2005
 lda #0
 sec
 sbc zoomy
 beq *+5
 sec
 sbc #16              ; 240 - zoomy
 sta $2005
 lda #$a0
 sta $2000
 lda scmask
 ldx tdone
 bne @nr
 ldx REC+10
 cpx #0
 beq @nr
 tay
 txa
 and #2
 beq @nr2
 tya
 ora #$20             ; red while the words come
 bne @nr
@nr2: tya
@nr: sta $2001
 inc vcount
 inc sclk
 lda sclk
 and #7
 bne @nzm
 lda zoomy
 beq @nzm
 dec zoomy
@nzm: jsr anim
 lda fclk
 cmp #2
 bne @nsh
 lda REC+9
 beq @nsh
 lda #11
 jsr sfx
@nsh: jsr speak
 jsr sound
 jsr pad
 jsr rand
 jsr actors
 lda sflag           ; title waits for ever
 lsr
 bcs @btn
 lda tdone
 beq @btn
 inc wclk
 beq @out
@btn: lda sflag
 lsr
 bcc @b9
 lda sclk
 cmp #20
 bcc @go
 lda joynew
 and #$10
 beq @b9
 lda #0
 sta split
 lda #$10
 sta skip
 bne @out
@b9: lda joynew
 and #$b0
 beq @go
 lda sclk
 cmp #20
 bcc @go
 lda joynew
 and #$20
 beq @a
 sta skip
 bne @out
@a: lda tdone
 bne @out
 lda #1              ; A first completes the text
 sta fast
 lda #0
 sta joynew
@go: jmp sloop
@out: lda REC+10       ; the picture drowns in blood
 and #4
 beq @nb
 jsr waitv
 ldx #15
@rd: lda CPAL,x
 cmp #$0f
 beq @r1
 lsr
 lsr
 lsr
 lsr
 tay
 lda REDS,y
 sta CPAL,x
@r1: dex
 bpl @rd
 jsr palfade
 lda #0
 sta $2006
 sta $2006
 lda #3
 jsr sfx
 lda #28
 sta wclk
@bl: inc vcount
 jsr sound
 jsr waitv
 dec wclk
 bne @bl
@nb: lda pmode         ; fade out
 beq @nv
 lda #$0f
 sta $4015
 lda #0
 sta pmode
 lda #$fe
 sta PC
@nv: lda fade
 beq @fx
@fo: jsr waitv
 jsr waitv
 jsr palfade
 lda #0
 sta $2006
 sta $2006
 inc vcount
 jsr sound
 dec fade
 bne @fo
@fx: jsr waitv
 lda #0
 sta $2001
 sta $2000
 sta joynew
 lda #$44
 sta $5105
 rts
PHV: .byte $00,$55,$aa
SHK: .byte 0,3,0,253
REDS: .byte $06,$16,$16,$26
anim: lda anit         ; phases: loop, once, or rare visits
 beq @r
 dec anit
 bne @r
 lda REC+6
 sta anit
 ldx phase
 inx
 cpx REC+5
 bcc @set
 lda REC+7
 lsr
 bcs @r               ; once: stay on the last
 ldx #0
 lda REC+7
 beq @set
 lda rnd
 and #127
 adc #50
 sta anit
@set: stx phase
@r: rts
waitv: lda #0
 sta nmif
@w: lda nmif
 beq @w
 rts
; palette, each colour darkened by (7-fade)/2 steps
palfade:
 lda fade
 lsr
 eor #3
 bpl *+4
 lda #0
 cmp #4
 bcc *+4
 lda #0
 asl
 asl
 asl
 asl
 sta t0
 lda #$3f
 sta $2006
 ldy #0
 sty $2006
@p: lda CPAL,y
 jsr @one
 cpy #16
 bne @p
 ldy #0
@q: lda SPALT,y
 jsr @one
 cpy #16
 bne @q
 rts
@one: sec
 sbc t0
 bcs *+4
 lda #$0f
 sta $2007
 iny
 rts
; text: hi,lo of the VRAM address, letters, $FE = next line follows, $FF = end
nexttext:
 lda #0
 sta fast
 ldy #0
 lda (txt),y
 cmp #$ff
 bne @g
 sta tdone
 rts
@g: sta tva+1
 iny
 lda (txt),y
 sta tva
 lda txt
 clc
 adc #2
 sta txt
 bcc @r
 inc txt+1
@r: rts
typer: lda tdone
 bne @r
 lda fast
 bne @go
 lda sclk
 lsr
 bcs @r
@go: ldy #0
 lda (txt),y
 cmp #$fe
 beq @line
 cmp #$ff
 beq @end
 clc
 adc fbase
 tax
 lda #$24            ; into all three pictures
 sta $5105
 lda tva+1
 ldy tva
@w: sta $2006
 sty $2006
 stx $2007
 clc
 adc #4
 cmp #$2c
 bcc @w
 lda fast
 bne @adv
 lda #10
 jsr sfx
@adv: inc tva
 inc txt
 bne @r
 inc txt+1
@r: rts
@end: sta tdone
 rts
@line: inc txt
 bne *+4
 inc txt+1
 jmp nexttext
REC=$6000
CPAL=$6040
CTX=$6100
; ---- voice: two chained delta samples in one 8K bank at $C000 (only code at $E000 and in this bank may run meanwhile)
speak: ldx voice
 cpx #255
 beq @r
 lda vst
 beq @w0
 cmp #1
 bne @cnt
 lda #0              ; second sample queued behind the first
 clc
 adc #$40
 sta $4012
 lda VLEN,x
 sta $4013
 inc vst
 rts
@cnt: inc vst
 lda vst
 cmp #64             ; second part surely running: do not loop
 bne @c2
 lda #$0c
 sta $4010
@c2: lda vst
 cmp #130
 bne @r
 lda #0
 sta pmode
 lda #$fe
 sta PC
 lda #255
 sta voice
@r: rts
@w0: lda sclk
 cmp #24
 bcc @r
 lda #$40
 sta pmode
 txa
 clc
 adc #VOBANK
 sta PC
 lda #$40
 sta $4011
 lda #$4c             ; 16.9 kHz, as cartridges of the time could afford
 sta $4010
 lda #0
 sta $4012
 lda #$ff
 sta $4013
 lda #$0f
 sta $4015
 lda #$1f
 sta $4015
 inc vst
 rts
; ---- actors. record: kind, anim, size, x, xhi, speed (1/4 px), foot, delay, palette
preload:
 lda #0
 sta slot
 sta an
 ldx #0
 lda #SPRBANK
@z: sta abank,x
 inx
 cpx #4
 bne @z
 ldx #0
@zz: lda #$f8
 sta OAM0,x
 inx
 bne @zz
@act: lda an
 asl
 asl
 asl
 clc
 adc an
 clc
 adc #26
 tay
 ldx an
 lda (sp),y
 sta aK,x
 cmp #255
 beq @done
 iny
 lda (sp),y
 sta aA,x
 iny
 lda (sp),y
 sta aZ
 iny
 lda (sp),y
 sta aX,x
 iny
 lda (sp),y
 sta aXh,x
 iny
 lda (sp),y
 sta aV,x
 iny
 lda (sp),y
 sta aF,x
 iny
 lda (sp),y
 sta aD,x
 iny
 lda (sp),y
 sta aP,x
 lda #0
 sta aXf,x
 sta aT,x
 lda slot
 sta aS,x
; copy each picture of the animation
 lda aA,x
 asl
 asl
 asl
 tay
 lda ANIM,y
 sta acnt
 iny
 sty anp
@fr: ldy anp
 lda ANIM,y
 inc anp
 pha
 lda aZ
 sta t0
 ldx an
 lda aK,x
 tay
 pla
 jsr metafar
 inc slot
 dec acnt
 bne @fr
 inc an
 lda an
 cmp #4
 bne @act
@done: rts
actors:
 ldx #0
 stx an
 stx oamp
@a: ldx an
 cpx #4
 beq @hide
 lda aK,x
 cmp #255
 bne @on
@hide: ldx oamp
 lda #$f8
@h: sta OAM0,x
 inx
 inx
 inx
 inx
 bne @h
 rts
@on: lda aD,x
 beq @mv
 dec aD,x
 jmp @nx
@mv: lda aV,x         ; x += speed/4
 ldy #0
 cmp #0
 bpl *+3
 dey
 sta t0
 sty t1
 lda aXf,x
 clc
 adc t0
 sta aXf,x
 lda t1
 adc #0
 sta t1
 lda aXf,x           ; whole pixels = fraction / 64
 lda aX,x
 clc
 adc t1
 sta aX,x
 lda t1
 bmi @ng
 lda aXh,x
 adc #0
 jmp @sh
@ng: lda aXh,x
 adc #$ff
@sh: sta aXh,x
 cmp #1              ; walked off the right side: come back on the left
 bne @in
 lda aX,x
 cmp #64
 bcc @in
 lda #$c0
 sta aX,x
 lda #$ff
 sta aXh,x
@in: inc aT,x
 lda aA,x
 asl
 asl
 asl
 tay
 lda ANIM,y
 sta t2              ; pictures
 lda ANIM+7,y        ; bit 7: hold the last one
 sta t3
 lda aT,x
 lsr
 lsr
 lsr
 cmp t2
 bcc @f
 bit t3
 bpl @wrap
 ldy t2
 dey
 tya
 pha
 dec aT,x
 pla
 jmp @f
@wrap: lda #0
 sta aT,x
@f: clc
 adc aS,x
 lsr
 sta ptr+1
 lda #0
 ror
 sta ptr
 lda ptr+1
 clc
 adc #>MSW
 sta ptr+1
 ldy #0
 lda (ptr),y
 sta abank,x
 iny
 lda (ptr),y
 sta sN
 iny
 txa
 lsr
 ror
 ror
 sta sBase
 lda aP,x
 sta sPal
 lda aF,x
 sta sFt
 sec
 lda aX,x
 sbc #64
 sta sBl
 lda aXh,x
 sbc #0
 sta sBh
 ldx oamp
@l: lda (ptr),y
 iny
 clc
 adc sBl
 sta OAM0+3,x
 lda sBh
 adc #0
 bne @no
 lda (ptr),y
 clc
 adc sFt
 sta OAM0,x
 iny
 lda (ptr),y
 ora sBase
 sta OAM0+1,x
 lda sPal
 sta OAM0+2,x
 inx
 inx
 inx
 inx
 beq @full
 jmp @k
@no: iny
@k: iny
 dec sN
 bne @l
 stx oamp
@nx: inc an
 jmp @a
@full: rts
.wram skip
.wram scb
.wram pmode
.wram fade
.wram tdone
.wram sclk
.wram wclk
.wram vst
.wram fast
.wram fclk
.wram phase
.wram anit
.wram zoomy
.wram fbase
.wram voice
.wram sflag
.wram scmask
.wram slot
.wram an
.wram acnt
.wram anp
.wram aZ
.wram tva,2
.wram abank,4
.wram aK,4
.wram aA,4
.wram aX,4
.wram aXh,4
.wram aXf,4
.wram aV,4
.wram aF,4
.wram aD,4
.wram aP,4
.wram aT,4
.wram aS,4
.zp sp,2
.zp txt,2
.py
def bs(n,l): emit(f'{n}: .byte '+','.join(str(v) for v in l))
A=[[0,1,2,3],[4,4,5,5],[7,8,9,10,11],[11],[0,2],[0,0,0,4,5,5]]
bs('ANIM',sum(([len(a)]+(a+[0]*6)[:6]+[128 if k in(2,3) else 0] for k,a in enumerate(A)),[]))
bs('VLEN',VLEN); bs('SPALT',SPALT)
bs('SCNB',[s[0] for s in SCN]); bs('SCNL',[s[1]&255 for s in SCN]); bs('SCNH',[s[1]>>8 for s in SCN]); bs('SEQ',SEQ); bs('SQL',SQL); bs('STG',STG); bs('SGL',SGL); bs('BOSSK',BOSSK)
.endpy
.py
bs('PALG',PALG); bs('NTG',NTG)
bs('LVB',LVB); bs('LVL',[v&255 for v in LVA]); bs('LVH',[v>>8 for v in LVA])
.endpy
startvid: jsr hudclr
 jmp gamevideo
.py
PV=['pxl','pxh','pyl','pyh','pang','psec','hp','ammo','hasscat','weapon','fireT','hurtT','pickT','bob','turnv','tgt','vel+0','vel+1','vel+2','vel+3']
emit('clone:'); 
for i,v in enumerate(PV): emit(f' lda {v}\n sta pp+{i}')
emit(' inc pp+3\n inc pp+3\n lda #0\n sta who\n rts')
.endpy
starters:            ; players take their places
 bit split
 bmi @two
 jmp oneview
@two: jsr clone
 lda saveP
 cmp #50
 bcs *+4
 lda #50
 sta PHP
 lda saveP+1
 cmp #20
 bcs *+4
 lda #20
 sta PAMMO
 lda saveP+2
 sta PSCAT
 sta PWEAP
 ldx nO
 stx plx
 inc nO
 lda #255
 sta oTy,x
 lda #7
 jsr setmsg
 lda hp
 cmp #50
 bcs *+4
 lda #50
 sta hp
 rts
ABINI: .byte 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0
 .byte $55,$55,$55,$55,$55,$55,$55,$55,$55,$55,$55,$55,$55,$55,$55,$55,$a5,$a5,$a5,$a5,$a5,$a5,$a5,$a5
bankbend:
hudclr: lda #0          ; the side-scrolling part leaves its own panel behind
 ldx #63
@c: sta hudbuf+32,x
 dex
 bpl @c
 jmp starters
hpfloor: lda ammo
 cmp #20
 bcs *+7
 lda #20
 sta ammo
 lda hp
 cmp #50
 bcs *+4
 lda #50
 sta hp
 rts
