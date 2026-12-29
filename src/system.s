; ================================================================ reset
reset:
 sei
 cld
 lda #3
 sta $5100
 lda #$80
 sta PA
 jmp $A000
gogame: lda #$81       ; tables back in, and play
 sta PA
 jmp gameloop
goside: sta PA         ; A = data bank of a side-scrolling location
 lda #SIDEBK
 sta P8
 sta gbank
 jsr $8000
 lda #$82
 sta P8
 sta gbank
 lda #$80
 sta PA
 rts
.wram fpsn
gameloop:
 bit split
 bpl @one
 lda #3
 sta dt
 sta tick
 jsr picture2
 lda #$1e
 ldx tintH
 beq *+4
 lda #$3e
 ldx tintP
 beq *+4
 lda #$5e
 sta tintn
 lda #PACE2
 sta pace
 jmp workend
@one: lda #0
 sta pace
 sta tick
 clc
 lda tacc
 adc dt
 cmp #3
 bcc @nt
 sbc #3
 cmp #3
 bcc *+4
 lda #2
 inc tick
@nt: sta tacc
 lda joy
 sta pjoy
 lda pjoyn            ; presses wait for the clock
 ora joynew
 sta pjoyn
 jsr player
 lda tick
 beq @still
 lda #0
 sta pjoyn
 jsr things
@still:
 lda curbuf
 beq @b0
 lda #30
@b0: sta jsel
 lda #0
 sta oamp
 sta sprbank+3
 sta sprbank+4
 sta sprbank+5
 lda curbuf
 lsr
 ror
 sta oamsel
 lda weapon
 clc
 adc #SPRBANK
 sta sprbank+2
 jsr drawworld
 jsr doorattr
 jsr projall
@tear: lda ready      ; this sprite page may still be on screen: wait for the flip
 bne @tear
 lda #124
 jsr plus          ; the crosshair always owns the first sprite
 jsr blood
 jsr drawgun
 jsr drawlist
 jsr oamclear
 jsr hud
; screen tint
 lda #$1e
 ldx hurtT
 beq @nh
 ldy tick
 beq *+5
 dec hurtT
 lda #$3e
 bne @tn
@nh: ldx pickT
 beq @tn
 ldy tick
 beq *+5
 dec pickT
 lda #$5e
@tn: sta tintn
; hold the picture until its PACE slot, then hand it to the blanking IRQ
workend:
 lda vcount
 sec
 sbc lastv
 cmp maxv
 bcc @ps
 sta maxv
@ps: lda vcount
 sec
 sbc lastv
 cmp pace
 bcc @ps
@wr: lda ready
 bne @wr
 lda vcount
 tax
 sec
 sbc lastv
 cmp #5               ; after a pause or a load: one ordinary step
 bcc *+4
 lda #3
 sta dt
 stx lastv
 ldx #3
@cb: lda sprbank+2,x
 sta pend,x
 dex
 bpl @cb
 lda curbuf
 sta upbuf
 eor #1
 sta curbuf
 lda #1
 sta ready
 inc frames
 bne @f1
 inc frames+1
@f1:
@pc:
 lda joynew
 and #$10
 beq @np
@pause: lda #0      ; START pauses
 sta joynew
@pw: lda joynew
 and #$10
 beq @pw
@np: lda #0
 sta joynew
 lda hp
 bit split
 bpl *+5
 ora PHP
 cmp #0
 beq @die
 lda exitf
 bne @done
@gl: jmp gameloop
@die: jsr settle
 lda #$80
 sta PA
 jmp $A006
@done:
 jsr settle
 lda #$80
 sta PA
 jmp $A003
settle: ldx #40
@l: lda vcount
@w: cmp vcount
 beq @w
 dex
 bne @l
 rts
.wram seqx
.ram pend,4
.wram pace
.wram tintn
.ram dbank,4

; ================================================================ bank 0 calls (A = argument)
; copy sprite list Y/A/t0 into work buffer number `slot`; only fixed code may do this, bank 0 is unmapped meanwhile
MSW=$7A00            ; 12 sprite lists of 128 bytes, shared with the in-game ALT pages
metafar: ldx #$82         ; the gameplay bank holds the tables
 stx P8
 jsr metaptr
 lda slot
 lsr
 clc
 adc #>MSW
 sta ptr2+1
 lda slot
 lsr
 lda #0
 ror
 sta ptr2
 ldy #0
@c: lda (ptr),y
 sta (ptr2),y
 iny
 bpl @c
 lda #$80
 sta PA
 rts
; set scroll, zone-0 tiles, scanline counter, rendering on (inside vblank)
videoon:
 lda #0
 sta zi
 tax
@bg: txa
 sta BGB,x
 inx
 cpx #4
 bne @bg
 lda #$20
 ora shownt
 sta $2000
 bit $2002
 lda #0
 sta $2005
 sta $2005
 lda #48
 sta ILINE
 lda ICTL
 lda #$80
 sta ICTL
 lda ppumask
 sta $2001
 rts

; ================================================================ IRQ: tile-bank zones, HUD split, blanking upload
ZN: .byte 72,88,96,104,120,144,176,216 ; line of the next interrupt
ZB: .byte 4,8,12,28,24,20,16,32
nmi: jmp (nvec)
irq: jmp (ivec)
.zp nvec,2
.zp ivec,2
.wram gbank          ; the code bank to put back after the sound
nmi0: inc nmif        ; only says that vertical blank has begun
 rti
.zp nmif
irq0:
 pha
 txa
 pha
 tya
 pha
 lda ICTL
 ldx zi
 cpx #8
 beq @blank
 lda ZN,x
 sta ILINE
 inc zi
 cpx #7
 beq @hud
 lda ZB,x
 tax
 ldy #DLY
@d: dey
 bne @d
@four: stx BGB
 inx
 stx BGB+1
 inx
 stx BGB+2
 inx
 stx BGB+3
 pla
 tay
 pla
 tax
 pla
 rti
@hud:
 lda #$20
 sta $2000
 lda #$0a
 ldx #32
 ldy #DLY
@d2: dey
 bne @d2
 sta $2001
 beq @four
 bne @four
@blank:
 lda #0
 sta $2001
 sta nmif
 lda #$a4
 sta $2000
 lda shownt
 eor #1
 asl
 asl
 ora #$20
 sta uphi
 ldx #0
 lda upst
 bne @up
 lda ready
 beq @u0
 lda #2
 sta upst
@up: cmp #1
 bne @u0
 ldx #16
@u0:
 lda upbuf
 bne @u1
 jsr upload0
 jmp @u2
@u1: jsr upload1
@u2:
 lda #$a0
 sta $2000
 jsr extras
; one HUD row per frame
 ldx hudrow
 lda #$22
 cpx #0
 beq *+4
 lda #$23
 sta $2006
 txa
 clc
 adc #$e0
 sta $2006
.py
for i in range(32): emit(f' lda hudbuf+{i},x\n sta $2007')
.endpy
 txa
 clc
 adc #32
 cmp #96
 bne @hr
 lda #0
@hr: sta hudrow
; upload state machine: two halves, then flip
 lda upst
 beq @nf
 cmp #2
 bne @s1
 lda #1            ; first half done this blank
 sta upst
 bne @nf
@s1: lda #0        ; second half done: flip
 sta upst
 sta ready
 lda shownt
 eor #1
 sta shownt
 ldx #>OAM0
 lda upbuf
 beq @o0
 ldx #>OAM1
@o0: stx dispoam
 lda tintn          ; the tint changes together with the picture
 sta ppumask
 ldx #3
@cb: lda pend,x
 sta dbank,x
 dex
 bpl @cb
@nf:
 lda #0
 sta $2003
 lda dispoam
 sta $4014
.py
for i in range(4): emit(f' lda dbank+{i}\n sta SPB+{i}')
.endpy
@v: lda nmif         ; polling $2002 here can swallow the flag and lose a whole frame
 beq @v
 jsr videoon
 inc vcount
 jsr mouse
 jsr pad
 jsr sound
 pla
 tay
 pla
 tax
 pla
 rti
.py
for b in(0,1):
    emit(f'''upload{b}:
 txa
 clc
 adc #16
 sta nmis
@l{b}: lda uphi
 sta $2006
 txa
 ora #$40
 sta $2006''')
    for r in list(range(10))+list(range(9,-1,-1)): emit(f' lda BUF{b}+{r*32},x\n sta $2007')
    emit(f' inx\n cpx nmis\n bne @l{b}\n rts')
.endpy

rand: lda rnd
 asl
 rol rnd+1
 bcc @k
 eor #$2d
@k: sta rnd
 eor vcount
 rts

; ================================================================ joypad -> joy (A B Sel St U D L R)
pad:                 ; delta-sample fetches can corrupt a read, so read until two passes agree
 lda joy
 sta joyold
 jsr @read
@again: lda joy
 sta joyt
 jsr @read
 lda joy
 cmp joyt
 bne @again
 lda joyold
 eor #$ff
 and joy
 ora joynew
 sta joynew
 bit split
 bpl @r
 lda joy2             ; second pad, same precaution
 sta joyold
 jsr @read2
@ag2: lda joy2
 sta joyt
 jsr @read2
 lda joy2
 cmp joyt
 bne @ag2
 lda joyold
 eor #$ff
 and joy2
 ora joynew2
 sta joynew2
@r: rts
@read2: lda #1
 sta $4016
 sta joy2
 lsr
 sta $4016
@l2: lda $4017
 and #3
 cmp #1
 rol joy2
 bcc @l2
 rts
.zp joy2
.zp joynew2
@read: lda #1
 sta $4016
 sta joy
 lsr
 sta $4016
@l: lda $4016
 and #3
 cmp #1
 rol joy
 bcc @l
 rts
.zp joyt

; ================================================================ sound
song: cmp cursong      ; A = song; the one that is playing goes on
 beq @r
 sta cursong
 clc
 adc #1
 sta songq
@r: rts
.zp fvec,2
.wram cursong
.wram mbank
.wram msng
.wram mredo
.wram dfx
sfx: tay            ; A = id, preserves X; the louder of two requests wins
 lda SFP,y
 cmp sfxp
 bcc @r
 sta sfxp
 iny
 sty sfxq
@r: rts
.wram songq
.wram sfxq
.wram sfxp
sound:               ; the engine lives in its own bank; gameplay is mapped back afterwards
 lda pmode
 bne @voice
 lda #SNDBANK
 sta P8
 jsr $8000
 lda #0
 sta sfxp
 lda mbank
 sta P8
 ldx msng             ; 255 = nothing new
 inx
 beq @t
 dex
 txa
 ldx #255
 stx msng
 jsr $8003
@t: lda mredo          ; speech has used the chip
 beq @k
 jsr $8006
 lda #0
 sta mredo
@k: jsr $8000
 lda gbank
 sta P8
 rts
@voice: sta mredo
 lda #$30     ; speech has the stage to itself
 sta $4000
 sta $4004
 sta $400C
 lda #$80
 sta $4008
 rts
.py
def bs(n,l): emit(f'{n}: .byte '+','.join(str(v) for v in l))
bs('SFP',[f[0] for f in FX])
.endpy
codeend:
.align 64
DPCM: .bin DPCM
dpcmend:
.org $FFFA
 .word nmi,reset,irq
