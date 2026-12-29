; ================================================================ the side-scrolling parts: 60 frames a second, one 8K code bank at $8000
; $A000 holds the bank of the location (rooms, blocks, sprite lists). The map of a room is unpacked to $6000: one page a screen, 16 bytes a column.
.org $8000
 jmp sideinit
.py
Z='''cxl cxh lcol hxs hxl hxh hys hy hvxs hvx hvys hvy face gnd wall coyo jbuf dash inv cool pose heat ctl o n a0 a1 a2 a3 a4 a5 bxl bxh by fl slotb op colm sready colh coll shk spl spr2 rndx adsh ladr'''.split()
assert len(Z)<=53,len(Z)
for i,n in enumerate(Z): emit(f'{n}=t0+{i}')
A='ot oxs ox oxh oys oy ovxs ovx ovys ovy ost otm ohp ofr ofl odr oag ogd'.split()     # 32 objects: 0-9 creatures, 10-15 his shots, 16-21 theirs, 22-31 blood and bits
for i,n in enumerate(A): emit(f'{n}=$6E00+{i*32}')
V='colb,26 cola,7 cap,1 pq,24 pqn,1 pald,1 room,1 rooms,1 wind,1 windt,1 fric,1 nscr,1 spb,8 bgs,4 upS,1 upB,1 sprp,2 loc,1 lim,1 limh,1 safx,1 safh,1 safy,1 hudn,1 swi,1 done,1 flsh,1 fade2,1 kn,1 gt,1 kick,1 mirr,1 look,1 warp,1 slip,1 mus,1 wph,1 ntw,1 stage2,1 lmask,1 grv,1 vmx,1 swim,1 lift,1 lt,1 crum,1 belt,1 rgT,8 rgL,8 rgH,8 rgI,8'.split()
p=0x6E00+len(A)*32
for v in V:
    n,k=v.split(','); emit(f'{n}=${p:X}'); p+=int(k)
assert p<=0x7300,hex(p)
.endpy
MAP=$6000
; ---- header of the location bank, see tools/side.py
RT=$A000             ; room table: 2 bytes each
HP_L=$A010           ; hero poses
HP_H=$A050
EP_L=$A090           ; creature pictures
EP_H=$A0D0
ACC=$28
VMAX=$0200

sideinit:
 sei
 lda #0
 sta $2000
 sta $2001
 sta ICTL
 sta done
 sta exitf
 sta $5104          ; the cartridge's own picture memory becomes the strip below
 sta hurtT
 sta room
 lda #<snmi
 sta nvec
 lda #>snmi
 sta nvec+1
 lda #<sirq
 sta ivec
 lda #>sirq
 sta ivec+1
newroom:
 lda #0
 sta $2000
 sta $2001
 sta ICTL
 sta sready
 lda #$44
 sta $5105
 lda room
 asl
 tax
 lda RT,x
 sta ptr
 lda RT+1,x
 sta ptr+1
; room header: map pages, start x, start y, wind, friction, flags, picture banks (upper, tiles, lively, far), palettes 32, list 2, map 2, sprite banks 8, upper
 ldy #0
 lda (ptr),y
 sta nscr
 sec
 sbc #1
 sta limh
 iny
 lda (ptr),y
 sta hxl
 iny
 lda (ptr),y
 sta hy
 iny
 lda (ptr),y
 sta wind
 iny
 lda (ptr),y
 sta fric
 iny
 lda (ptr),y
 sta rooms
 iny
 lda (ptr),y
 sta upB
 ldx #0
@bg: iny
 lda (ptr),y
 sta bgs,x
 inx
 cpx #4
 bne @bg
 ldx #0
@pl: iny
 lda (ptr),y
 sta pal,x
 inx
 cpx #32
 bne @pl
 iny
 lda (ptr),y
 sta spl
 iny
 lda (ptr),y
 sta spr2
 iny
 lda (ptr),y
 sta ptr2
 iny
 lda (ptr),y
 sta ptr2+1
 iny
 lda (ptr),y
 sta upS
 ldx #0
@sb: iny
 lda (ptr),y
 sta spb,x
 inx
 cpx #8
 bne @sb
.py
for n in 'lmask grv vmx swim lift'.split(): emit(f' iny\n lda (ptr),y\n sta {n}')
.endpy
; map: count, value pairs until 0
 lda #0
 sta ptr
 lda #>MAP
 sta ptr+1
@m: ldy #0
 lda (ptr2),y
 beq @md
 tax
 iny
 lda (ptr2),y
 pha
 clc
 lda ptr2
 adc #2
 sta ptr2
 bcc @q1
 inc ptr2+1
@q1:
 pla
 ldy #0
@mf: sta a4
 cmp #0
 bne @mw
 lda ptr              ; the distance: a pattern of 4 x 4 blocks
 and #3
 asl
 asl
 sta a4
 lda ptr
 lsr
 lsr
 lsr
 lsr
 and #3
 ora a4
 sta (ptr),y
 lda #0
 beq @mn
@mw: sta (ptr),y
@mn:
 inc ptr
 bne @q2
 inc ptr+1
@q2:
 dex
 bne @mf
 beq @m
@md:
 lda hxl
 sta safx
 lda hy
 sta safy
 lda #0
 ldx #0
@cl: sta ot,x
 sta ovxs,x
 sta ovx,x
 sta oag,x
 inx
 cpx #32
 bne @cl
 sta cxl
 sta cxh
 sta lcol
 sta hxs
 sta hxh
 sta hys
 sta hvxs
 sta hvx
 sta hvys
 sta hvy
 sta wall
 sta coyo
 sta jbuf
 sta dash
 sta cool
 sta heat
 sta ctl
 sta colm
 sta shk
 sta adsh
 sta pqn
 sta safh
 sta windt
 sta lt
 sta crum
 sta belt
 sta flsh
 sta swi
 sta kn
 sta gt
 sta joynew
 sta pald
 lda #1
 sta gnd
 sta face
 lda #90
 sta inv
 lda #106
 sta look
; picture memory: 34 columns, then the rest on the way
 lda #$24
 sta $2000
 lda #0
 sta colm
@fc: lda colm
 jsr mkcol
 jsr putcol
 inc colm
 lda colm
 cmp #40
 bne @fc
 lda #39
 sta lcol
; both far pictures off, own screen strip empty: written outside the picture the chip stores zero
 lda #0
 tay
@ex: sta $5C00,y
 sta $5D00,y
 sta $5E00,y
 sta $5F00,y
 iny
 bne @ex
 jsr hudrows
 lda #8
 sta fade2
 jsr palput
 lda #0
 sta nmif
 lda #$a0
 sta $2000
@vv: lda nmif
 beq @vv
 lda #0
 ldx #7
@rg: sta rgT,x
 dex
 bpl @rg
 sta joynew
 lda #$ff             ; a button still down from before is not a press
 sta joy
 cli
; ---------------------------------------------------------------- one frame
sframe:
 lda joynew
 and #$10
 beq @np
 lda #0
 sta joynew
@pz: lda joynew      ; START pauses
 and #$10
 beq @pz
 lda #0
 sta joynew
@np:
 inc gt
 lda fade2
 beq @fd
 lda gt
 and #1
 beq @fd
 dec fade2
 lda #1
 sta pald
@fd: jsr hudrows        ; first thing in the frame: the strip is sent at its end
 jsr hero
 lda joynew           ; presses are used up, START excepted
 and #$10
 sta joynew
 jsr camera
 jsr spawn
 jsr regrow
 jsr objects
 jsr sdraw
 jsr scroll
 lda done
 bne @end
 lda hp
 beq @dead
 lda #1
 sta sready
@w: lda sready
 bne @w
 jmp sframe
@end: cmp #2
 beq @out
 jsr fadeout
 inc room
 lda room
 cmp rooms
 beq @out
 lda #0
 sta done
 jmp newroom
@dead: lda #70       ; he falls, blood keeps coming
 sta a5
@dl: lda a5
 pha
 lda #255
 sta inv
 inc gt
 jsr hfall
 jsr objects
 jsr sdraw
 lda gt
 and #7
 bne @nb
 jsr heroblood
@nb: lda #1
 sta sready
@w2: lda sready
 bne @w2
 pla
 sec
 sbc #1
 sta a5
 bne @dl
 jsr fadeout
@out:
 sei
 lda #0
 sta $2000
 sta $2001
 sta ICTL
 sta $5130
 lda room
 cmp rooms
 bne @nf
 inc exitf
@nf: rts
fadeout: lda #0
 sta fade2
@l: inc fade2
 lda #1
 sta pald
 sta sready
 ldx #3
@w: lda sready
 bne @w
 lda #1
 sta sready
 dex
 bne @w
 lda fade2
 cmp #8
 bne @l
 rts

; ---------------------------------------------------------------- palette with fade 0..8 (8 = black), picture must be off or in the blank
palput:
 bit $2002
 lda #$3f
 sta $2006
 lda #0
 sta $2006
 lda fade2
 asl
 asl
 asl
 and #$70
 sta a4
 ldx #0
@l: lda pal,x
 sec
 sbc a4
 bcs @q3
 lda #$0f
@q3:
 sta $2007
 inx
 cpx #32
 bne @l
 rts

; ================================================================ picture interrupt: the blank first, then the head of the new frame
snmi:
 pha
 txa
 pha
 tya
 pha
 inc nmif
 lda #$44             ; both halves of the world back in place of the strip
 sta $5105
 lda sready
 bne @go
 jmp @keep
@go:
 lda #0
 sta $2003
 lda #>OAM0
 sta $4014
 lda upS
 sta $5130
.py
for i in range(8): emit(f' lda spb+{i}\n sta $5120+{i}')
.endpy
 lda colh
 beq @noc
 jsr putcol2
 jmp @pdone
@noc: lda pald
 beq @nop
 lda #0
 sta pald
 jsr palput
 jmp @pdone
@nop: lda pqn          ; one block changes: blood on the floor, a broken wall
 beq @pdone
 jsr putblock
@pdone:
 lda #0
 sta sready
@keep:
 lda shk              ; the shake moves the scroll, not the world
 beq @ns
 dec shk
 and #3
 tax
 lda SHX,x
@ns: clc
 adc cxl
 bcc @s0
 lda cxl
@s0: sta a5s
 bit $2002
 sta $2005
 lda #0
 sta $2005
 lda cxh
 and #1
 ora #$a0
 sta $2000
 lda upB
 sta $5130
 lda bgs
 sta BGB
 clc
 adc #1
 sta BGB+1
 lda gt
 lsr
 lsr
 lsr
 and lmask
 clc
 adc bgs+1
 sta BGB+2
 lda cxl              ; the far layer goes half as fast: 32 pictures of it, two dots apart
 lsr
 lsr
 ldy lift           ; in the falling cage the rock flies up instead
 beq @nlf
 lda gt
@nlf: and #31
 clc
 adc bgs+2
 sta BGB+3
 lda #207
 sta ILINE
 lda ICTL
 lda #$80
 sta ICTL
 lda flsh
 beq @nfl
 dec flsh
 lda #$3e
 bne @m
@nfl: lda #$1e
@m: sta $2001
 inc vcount
 jsr pad
 jsr sound
 pla
 tay
 pla
 tax
 pla
 rti
.zp a5s
SHX: .byte 0,2,0,3

sirq:                ; line 208: the strip with the readings, kept in the cartridge's own picture memory
 pha
 txa
 pha
 tya
 pha
 lda ICTL
 lda #0
 sta $5130
 lda #$0a
 sta $2001
 lda #0
 sta $2005
 sta $2005
 lda #$a0
 sta $2000
 ldx #SDLY
@d: dex
 bne @d
 lda #$aa
 ldx #32
 ldy #33
 sta $5105
 stx BGB
 sty BGB+1
 lda #0
 sta ICTL
 jsr hudput           ; it can be written only while the picture is being drawn: one row a frame
 inc hudn
 lda hudn
 cmp #4
 bcc @q4
 lda #0
 sta hudn
@q4:
 pla
 tay
 pla
 tax
 pla
 rti
hudput: ldx hudn
 beq @r0
 dex
 beq @r1
 dex
 beq @r2
 ldx #31             ; colours of the strip
@at: lda #0
 sta $5FE0,x
 lda #68
 sta $5F40,x
 dex
 bpl @at
 rts
.py
for r in range(3): emit(f'@r{r}: ldx #31\n@l{r}: lda hudbuf+{r*32},x\n sta ${0x5F60+r*32:X},x\n dex\n bpl @l{r}\n rts')
.endpy

; ================================================================ map access
; X/Y untouched: A = x low, a1 = x high, a2 = y -> A = flags of the block (1 solid, 2 from above only, 4 hurts, 8 breaks, 16 hook, 32 way out, 64 belt)
; ptr = address of the block
at:
 and #$f0
 sta ptr
 lda a1
 cmp nscr
 bcs @wal
 adc #>MAP
 sta ptr+1
 lda a2
 cmp #208
 bcs @air
 lsr
 lsr
 lsr
 lsr
 ora ptr
 sta ptr
 sty a3
 ldy #0
 lda (ptr),y
 tay
 lda MTF,y
 bmi @clk
 ldy a3
 rts
@clk: tay              ; works by the clock: 72 frames of every 128
 and #64
 adc gt
 and #127
 cmp #72
 bcs @off
 tya
 and #$3f
 ldy a3
 cmp #0
 rts
@off: ldy a3
 lda #0
 rts
@wal: lda #1
 rts
@air: lda #0
 rts
MTF=$A110            ; 64 flags
MTB=$A150            ; what the block becomes when bloody or broken, 0 = nothing
MT0=$A190            ; four tiles and colours
MT1=$A1D0
MT2=$A210
MT3=$A250
MTC=$A290

; tile column A (0..) -> colb, cola, coll/colh
mkcol:
 sta a4
 lsr
 sta a0               ; block column
 lsr
 lsr
 lsr
 lsr
 cmp nscr
 bcc @q5
 lda limh
@q5:
 clc
 adc #>MAP
 sta ptr+1
 lda a0
 asl
 asl
 asl
 asl
 sta ptr
 ldy #0
 ldx #0
 lda a4
 lsr
 bcs @odd
@e: sty a2
 lda (ptr),y
 tay
 lda MT0,y
 sta colb,x
 lda MT2,y
 sta colb+1,x
 inx
 inx
 ldy a2
 iny
 cpy #13
 bne @e
 beq @at
@odd: sty a2
 lda (ptr),y
 tay
 lda MT1,y
 sta colb,x
 lda MT3,y
 sta colb+1,x
 inx
 inx
 ldy a2
 iny
 cpy #13
 bne @odd
@at:                 ; colours: both block columns of the 32-dot square
 lda ptr
 and #$e0
 sta ptr
 clc
 adc #16
 sta ptr2
 lda ptr+1
 sta ptr2+1
 ldx #0
 ldy #0
@a: jsr @quad
 inx
 cpx #7
 bne @a
 lda a4
 and #31
 sta coll
 lsr
 lsr
 ora #$c0
 sta cap
 lda a4
 and #32
 lsr
 lsr
 lsr
 ora #$20
 sta colh
 rts
@quad: lda (ptr),y    ; top left, top right, then the lower pair
 sty a2
 tay
 lda MTC,y
 sta a3
 ldy a2
 lda (ptr2),y
 tay
 lda MTC,y
 asl
 asl
 ora a3
 sta a3
 ldy a2
 iny
 cpy #13
 beq @last
 sty a2
 lda (ptr),y
 tay
 lda MTC,y
 asl
 asl
 asl
 asl
 ora a3
 sta a3
 ldy a2
 lda (ptr2),y
 tay
 lda MTC,y
 lsr
 ror
 ror
 ora a3
 sta a3
 ldy a2
 iny
@last: lda a3
 sta cola,x
 rts
putcol: jsr putcol2
 rts
putcol2:
 lda #$24
 sta $2000
 bit $2002
 lda colh
 sta $2006
 lda coll
 sta $2006
.py
for i in range(26): emit(f' lda colb+{i}\n sta $2007')
for i in range(7): emit(f' lda colh\n ora #3\n sta $2006\n lda cap\n ora #{i*8}\n sta $2006\n lda cola+{i}\n sta $2007')
.endpy
 lda #0
 sta colh
 rts

; one block on screen: queue entry = map column, page, row
putblock:
 dec pqn
 lda pqn
 asl
 asl
 tax
 lda #$a0
 sta $2000
 bit $2002
 ldy #0
@h: lda pq+1,x        ; address prepared by the queue: high, low; then block
 sta $2006
 lda pq,x
 sta $2006
 ldy pq+2,x
 lda MT0,y
 sta $2007
 lda MT1,y
 sta $2007
 lda pq+1,x
 sta $2006
 lda pq,x
 ora #32
 sta $2006
 lda MT2,y
 sta $2007
 lda MT3,y
 sta $2007
 lda pq+1,x
 ora #3
 sta $2006
 lda pq+3,x
 sta $2006
 lda pqa,x
 sta $2007
 rts
pqa=pqb
.wram pqb,24

; change the block at ptr (from `at`) to A, and show it
change:
 sty a3
 ldy #0
 sta (ptr),y
 ldy pqn
 cpy #5
 bcs @full
 sta a4
 tya
 asl
 asl
 tay
 lda a4
 sta pq+2,y
 lda ptr+1            ; page & 1 picks the picture half
 and #1
 asl
 asl
 ora #$20
 sta a5
 lda ptr              ; column 0-15, row 0-12 -> $2000 + row*64 + col*2
 and #15
 lsr
 lsr
 ora a5
 sta pq+1,y
 lda ptr
 and #3
 lsr
 ror
 ror
 sta a5
 lda ptr
 lsr
 lsr
 lsr
 and #$1e
 ora a5
 sta pq,y
 lda ptr              ; colour byte: $C0 + row/2*8 + col/2
 and #14
 asl
 asl
 sta a5
 lda ptr
 lsr
 lsr
 lsr
 lsr
 lsr
 ora a5
 ora #$c0
 sta pq+3,y
 lda ptr              ; gather the four colours from the map
 pha
 and #$ee
 sta ptr
 stx a5
 jsr @col
 sta a4
 inc ptr
 jsr @col
 asl
 asl
 asl
 asl
 ora a4
 sta a4
 lda ptr
 ora #16
 sta ptr
 jsr @col
 lsr
 ror
 ror
 ora a4
 sta a4
 dec ptr
 jsr @col
 asl
 asl
 ora a4
 sta pqa,y
 pla
 sta ptr
 inc pqn
 ldx a5
@full: ldy a3
 rts
@col: ldx #0
 lda (ptr,x)
 tax
 lda MTC,x
 rts

; ================================================================ the marine
.py
def poses(e): return e
.endpy
P_IDLE=0             ; order of the poses in tools/side.py: 24 for the pistol, 24 for the shotgun, then hurt and dead
P_RUN=2
P_JUMP=8
P_FALL=9
P_UP=10              ; the same ten looking up
P_DASH=20
P_WALL=21
P_CROUCH=22
P_HURT=46
P_DIE=47
hero:
 lda inv
 beq @q6
 dec inv
@q6:
 lda cool
 beq @q7
 dec cool
@q7:
 lda coyo
 beq @q8
 dec coyo
@q8:
 lda jbuf
 beq @q9
 dec jbuf
@q9:
 lda ctl
 beq @q10
 dec ctl
@q10:
 lda joynew
 and #$20
 beq @nsw
 lda hasscat
 beq @nsw
 lda weapon
 eor #1
 sta weapon
@nsw:
 lda joynew
 bpl @nj
 lda #6
 sta jbuf
@nj:
 lda dash
 beq @q11
 jmp @dashing
; ---- run: a push with a limit; the limit grows after a second at full speed
@q11:
 lda ctl
 bne @coast
 lda joy
 and #3
 beq @coast
 cmp #3
 beq @coast
 lsr
 bcc @left
 lda #1
 sta face
 lda #<ACC
 ldy hvx
 bpl @ra
 lda #<ACC*2+16       ; turning round bites harder
@ra: clc
 adc hvxs
 sta hvxs
 lda hvx
 adc #0
 sta hvx
 jmp @lim
@left: lda #0
 sta face
 lda #<ACC
 ldy hvx
 bmi @la
 lda #<ACC*2+16
@la: sta a0
 sec
 lda hvxs
 sbc a0
 sta hvxs
 lda hvx
 sbc #0
 sta hvx
@lim: jsr limit
 jmp @hd
@coast: lda ctl
 bne @hd
 lda #0
 sta heat
 lda fric
 ldy gnd
 bne @q12
 lsr
@q12:
 sta a0
 lda hvx
 bmi @cl
 lda hvxs
 sec
 sbc a0
 sta hvxs
 lda hvx
 sbc #0
 sta hvx
 bpl @hd
 bmi @stop
@cl: lda hvxs
 clc
 adc a0
 sta hvxs
 lda hvx
 adc #0
 sta hvx
 bmi @hd
@stop: lda #0
 sta hvx
 sta hvxs
@hd:
; ---- wind: a room may push
 lda wind
 beq @nw
 bpl @gust
 lda gnd              ; it breathes: 128 frames out, 128 frames in
 bne @nw
 lda gt
 bmi @in
 lda wind
 and #127
 clc
 adc hvxs
 sta hvxs
 bcc @nw
 inc hvx
 jmp @nw
@in: lda wind
 and #127
 sta a0
 sec
 lda hvxs
 sbc a0
 sta hvxs
 bcs @nw
 dec hvx
 jmp @nw
@gust: lda gt
 and #1
 bne @nw
 inc windt
 lda windt
 cmp #150              ; blows for a while, then rests
 bcs @nw
 lda gnd
 bne @nw
 sec
 lda hvxs
 sbc wind
 sta hvxs
 lda hvx
 sbc #0
 sta hvx
@nw:
; ---- jump
 lda jbuf
 beq @nojump
 lda gnd
 ora coyo
 beq @air
 lda joy              ; DOWN + A: slide
 and #4
 beq @jmp
 lda gnd
 beq @jmp
@slide: lda #18
 sta dash
 lda #0
 sta jbuf
 sta hvxs
 sta hvys
 sta hvy
 lda face
 bne @q13
 lda #$fc
 bne @q14
@q13:
 lda #4
@q14:
 sta hvx
 lda #4
 jsr sfx
 jmp @nojump
@jmp: lda #$20
 sta hvys
 lda #$fb
 sta hvy
 lda #0
 sta gnd
 sta coyo
 sta jbuf
 jmp @nojump
@air: lda wall
 beq @nowall
 lsr                  ; 1 = wall on the right, 2 = on the left
 lda #$fe
 bcs @q15
 lda #1
@q15:
 sta hvx
 bmi @q16
 lda #1
 bne @q17
@q16:
 lda #0
@q17:
 sta face
 lda #$80
 sta hvxs
 sta hvys
 lda #$fb
 sta hvy
 lda #7
 sta ctl
 lda #0
 sta jbuf
 beq @nojump
@nowall: jsr body      ; a hook in reach: up again
 lda #16
 jsr @hook
 bne @up
 lda joy
 and #4
 beq @strk
 lda adsh
 bne @nojump
 inc adsh
 bne @slide
@strk: lda swim        ; under water every press is a stroke
 beq @nojump
 lda #$60
 sta hvys
 lda #$fd
 sta hvy
 lda #0
 sta jbuf
 lda #4
 jsr sfx
 jmp @nojump
@up: lda #$40
 sta hvys
 lda #$fa
 sta hvy
 lda #0
 sta jbuf
 sta adsh
 lda #7
 jsr sfx
 jmp @nojump
@hook: sta a0
 lda hy
 sec
 sbc #34
 sta a2
 lda hxl
 jsr at
 and a0
 rts
@nojump:
 lda hvy              ; a short press is a short hop
 bpl @g
 cmp #$fe
 bcs @g
 lda joy
 bmi @g
 lda #$fe
 sta hvy
@g: jsr hgrav
 jsr carry
 jsr hmovex
 jsr hmovey
 jmp @act
@dashing:
 dec dash
 bne @dm
 jsr headroom         ; no room to stand up: keep sliding
 beq @dm
 lda #2
 sta dash
@dm: jsr carry
 jsr hmovex
 lda wall
 beq @q18
 lda #1
 sta dash
@q18:
 lda gnd
 beq @act
 jsr hgrav
 jsr hmovey
@act:
; ---- trigger: one careful shot at a time
 lda joy
 and #$40
 beq @nf
 lda cool
 bne @nf
 jsr fire
@nf: jsr hurts
 jsr pickpose
 rts

carry: lda belt        ; the belt takes him along, walls stop it
 beq @r
 lda hvx
 pha
 lda hvxs
 pha
 lda belt
 sta hvx
 lda #0
 sta hvxs
 jsr hmovex
 pla
 sta hvxs
 pla
 sta hvx
@r: rts
headroom: lda hxh
 sta a1
 lda hy
 sec
 sbc #26
 sta a2
 lda hxl
 jsr at
 and #1
 rts
body: lda hxh
 sta a1
 rts

limit:               ; |speed| <= 2.0, after 40 frames of it 3.25
 lda heat
 cmp #40
 lda #2
 bcc @q19
 lda #3
@q19:
 sta a0
 lda hvx
 bmi @n
 cmp a0
 bcc @ok
 lda a0
 sta hvx
 lda #0
 sta hvxs
 beq @hot
@n: clc
 adc a0
 bpl @ok
 lda #0
 sec
 sbc a0
 sta hvx
 lda #0
 sta hvxs
@hot: lda gnd
 beq @ok
 lda heat
 cmp #60
 bcs @ok
 inc heat
@ok: rts

hgrav:
 lda wall             ; slides slowly down a wall he leans on
 beq @f
 lda hvy
 bmi @f
 lda #0
 sta hvys
 lda #1
 sta hvy
 rts
@f: lda hvys
 clc
 adc grv
 sta hvys
 lda hvy
 adc #0
 sta hvy
 bmi @r
 cmp vmx
 bcc @r
 lda vmx
 sta hvy
 lda #0
 sta hvys
@r: rts

hmovex:
 lda #0
 sta wall
 lda hvx
 ora hvxs
 bne @go
 rts
@go: clc
 lda hxs
 adc hvxs
 sta hxs
 lda hxl
 adc hvx
 sta hxl
 lda hvx
 bmi @l
 lda hxh
 adc #0
 sta hxh
 clc
 lda hxl
 adc #7
 sta a4
 lda hxh
 adc #0
 sta a1
 jsr @probe
 beq @r
 lda a4               ; to the edge of the block
 and #$f0
 sec
 sbc #8
 sta hxl
 lda a1
 sbc #0
 sta hxh
 lda #1
 bne @hit
@l: lda hxh
 adc #$ff
 sta hxh
 bmi @edge
 sec
 lda hxl
 sbc #7
 sta a4
 lda hxh
 sbc #0
 sta a1
 bmi @edge2
 jsr @probe
 beq @r
 lda a4
 and #$f0
 clc
 adc #23
 sta hxl
 lda a1
 adc #0
 sta hxh
 lda #2
@hit: ldy gnd
 bne @h0
 ldy hvx
 sta wall
@h0: lda heat         ; at full speed cracked blocks give way
 cmp #40
 bcc @h1
 lda #0
 sta heat
@h1: lda #0
 sta hvx
 sta hvxs
 lda wall             ; it counts as a wall only while he pushes against it
 and joy
 sta wall
@r: rts
@edge:
@edge2: lda #0
 sta hxh
 sta hvx
 sta hvxs
 lda #8
 sta hxl
 rts
@probe: ldx #2
 lda dash
 beq @q20
 ldx #0
@q20:
@p: lda hy
 sec
 sbc PRY,x
 sta a2
 lda a4
 jsr at
 lsr
 bcs @s
 dex
 bpl @p
 lda #0
 rts
@s: lda dash          ; a slide breaks them too
 bne @sb
 lda heat
 cmp #40
 bcc @sr
@sb:
 ldy #0
 lda (ptr),y
 tay
 lda MTF,y
 and #8
 beq @sr
 jsr shatter
 lda #0
 rts
@sr: lda #1
 rts
PRY: .byte 3,15,27

hmovey:
 lda #0
 sta gnd
 sta belt
 clc
 lda hys
 adc hvys
 sta hys
 lda hy
 sta a5               ; where the feet were
 adc hvy
 sta hy
 lda hvy
 bpl @down
 lda hy
 sec
 sbc #30
 sta a2
 lda hy
 cmp #34
 bcc @bump0
 lda hxh
 sta a1
 lda hxl
 jsr at
 lsr
 bcc @r
 lda a2
 and #$f0
 clc
 adc #46
 sta hy
@bz: lda #0
 sta hvy
 sta hvys
@r: rts
@bump0: lda #34
 sta hy
 bne @bz
@down: lda hy
 cmp #207
 bcs @pit
 sta a2
 jsr @feet
 beq @r1
 lda a2
 and #$f0
 sta hy
 lda #0
 sta hys
 sta hvy
 sta hvys
 lda #1
 sta gnd
 sta hvys
 lda #0
 sta adsh
 lda #6
 sta coyo
 lda a4
 and #$48
 beq @plain
 jsr under
@plain:
 lda dash
 bne @r1
 lda gt               ; remember firm ground to come back to
 and #15
 bne @r1
 lda a4
 cmp #1
 bne @r1
 lda hxh              ; and far enough from the edge
 sta a1
 lda hxl
 clc
 adc #40
 bcc @s1
 inc a1
@s1: jsr at
 lsr
 bcc @r1
 lda hxh
 sta a1
 lda hxl
 sec
 sbc #24
 bcs @s2
 dec a1
@s2: jsr at
 lsr
 bcc @r1
 lda hxl
 sta safx
 lda hxh
 sta safh
 lda hy
 sta safy
@r1: rts
@pit: lda #15
 jsr hurt0
 lda safx
 sta hxl
 lda safh
 sta hxh
 lda safy
 sta hy
 lda #0
 sta hvx
 sta hvxs
 sta hvy
 sta hvys
 rts
@feet: clc
 lda hxl
 adc #5
 pha
 lda hxh
 adc #0
 sta a1
 pla
 jsr @foot
 bne @f1
 sec
 lda hxl
 sbc #5
 pha
 lda hxh
 sbc #0
 sta a1
 pla
@foot: jsr at
 sta a4
 lsr
 bcs @yes
 lsr
 bcc @no
 lda a5               ; a ledge holds only who comes from above it
 sec
 sbc #1
 eor a2
 and #$f0
 beq @no
@yes: lda #1
@f1: rts
@no: lda #0
 rts

under: and #$40        ; he stands on something special: a belt, or a rotten floor that lasts 24 frames
 beq @rot
 lda #1
 sta belt
 lda a4
 and #32
 beq @r
 lda #$ff
 sta belt
@r: rts
@rot: inc crum
 lda crum
 cmp #24
 bcc @r
 lda #0
 sta crum
 ldx #7               ; remember what stood here: it comes back
@fr: lda rgT,x
 beq @sl
 dex
 bpl @fr
 rts
@sl: lda #30
 sta rgT,x
 lda ptr
 sta rgL,x
 lda ptr+1
 sta rgH,x
 ldy #0
 lda (ptr),y
 sta rgI,x
 jmp shatter
regrow: lda gt
 and #7
 tax
 lda rgT,x
 beq @r
 dec rgT,x
 bne @r
 lda pqn
 cmp #4
 bcs @wait
 lda rgH,x            ; not while he is in its place
 sec
 sbc #>MAP
 cmp hxh
 bne @ok
 lda rgL,x
 and #$f0
 ora #8
 sec
 sbc hxl
 bcs @p
 eor #$ff
@p: cmp #20
 bcs @ok
@wait: lda #3
 sta rgT,x
@r: rts
@ok: lda rgL,x
 sta ptr
 lda rgH,x
 sta ptr+1
 lda rgI,x
 jmp change
hfall: jsr hgrav
 jsr hmovey
 lda gnd
 beq @r
 lda #0
 sta hvx
@r: lda #P_DIE
 sta pose
 rts

; what the block at his chest and feet does
hurts:
 lda hxh
 sta a1
 lda hy
 sec
 sbc #6
 sta a2
 lda hxl
 jsr at
 pha
 and #4
 beq @n
 lda #12
 jsr hurt
@n: pla
 and #32
 beq @r
 ldx #9               ; the way out stays shut while the big one lives
@b: lda ot,x
 cmp #5
 beq @r
 dex
 bpl @b
 lda #1
 sta done
@r: rts
hurt: ldy inv         ; A = damage
 bne hr
hurt0: sta a0
 lda hp
 sec
 sbc a0
 bcs @q21
 lda #0
@q21:
 sta hp
 lda #70
 sta inv
 lda #10
 sta ctl
 sta kick
 lda #0
 sta dash
 sta heat
 lda #$fd
 sta hvy
 lda face
 bne @q22
 lda #1
 bne @q23
@q22:
 lda #$fe
@q23:
 sta hvx
 lda #8
 sta shk
 lda #6
 jsr sfx
heroblood: lda hxl
 sta bxl
 lda hxh
 sta bxh
 lda hy
 sec
 sbc #18
 sta by
 lda #4
 jmp gore
hr: rts

pickpose:
 lda ctl
 beq @n
 lda inv
 cmp #58
 bcc @n
 lda #P_HURT
 bne @set0
@n: lda dash
 beq @nd
 lda #P_DASH
 bne @w
@nd: lda gnd
 bne @g
 lda wall
 beq @a
 lda #P_WALL
 bne @w
@a: lda hvy
 bmi @q24
 lda #P_FALL
 bne @q25
@q24:
 lda #P_JUMP
@q25:
 bne @u
@g: lda joy
 and #4
 beq @ng
 lda hvx
 bne @ng
 lda #P_CROUCH
 bne @w
@ng: lda hvx
 bne @run
 lda hvxs
 beq @id
@run: lda hvx         ; steps follow the ground covered
 bpl @ps
 eor #$ff
 clc
 adc #1
@ps: asl
 asl
 asl
 asl
 asl
 ora #12
 clc
 adc ladr
 sta ladr
 bcs @st
 lda swi
 jmp @r2
@st: lda swi
 clc
 adc #1
 cmp #6
 bcc @q26
 lda #0
@q26:
 sta swi
@r2: clc
 adc #P_RUN
 bne @u
@id: lda gt
 lsr
 lsr
 lsr
 lsr
 lsr
 and #1
@u: sta a0            ; looking up
 lda joy
 and #8
 beq @w0
 lda a0
 clc
 adc #P_UP
 bne @w
@w0: lda a0
@w: ldy weapon
 beq @set0
 clc
 adc #23
@set0: sta pose
 rts

; ---------------------------------------------------------------- the same two guns as inside
fire:
 lda weapon
 beq @pis
 lda ammo
 bne @sh
 lda #0
 sta weapon
@pis: lda #24
 sta cool
 lda #0
 jsr sfx
 lda #1
 bne @n
@sh: dec ammo
 lda #48
 sta cool
 lda #5
 sta shk
 lda #1
 jsr sfx
 lda #5
@n: sta a5
 lda joy
 and #12
 sta a4               ; 8 up, 4 down (only in the air)
 lda gnd
 beq @k
 lda a4
 and #8
 sta a4
@k: lda dash
 beq @q27
 lda #0
 sta a4
@q27:
 ldx #10
@f: lda ot,x
 beq @new
@nx: inx
 cpx #16
 bne @f
 jmp @kick
@new: lda #10
 sta ot,x
 lda #0
 sta oxs,x
 sta oys,x
 sta ovxs,x
 sta ovys,x
 sta ovx,x
 sta ovy,x
 lda hxl
 sta ox,x
 lda hxh
 sta oxh,x
 lda weapon
 sta ofr,x
 lda #44
 ldy weapon
 beq @q28
 lda #15
@q28:
 sta otm,x
 lda #1
 sta ohp,x
 lda hy
 sec
 sbc #18
 ldy dash
 beq @q29
 adc #8
@q29:
 sta oy,x
 ldy a5               ; spread
 lda SPRD-1,y
 sta a3
 lda SPRE-1,y
 sta a2
 lda a4
 and #12
 beq @side
 and #8
 beq @dn
 lda oy,x
 sec
 sbc #22
 sta oy,x
 lda #$f9
 bne @v
@dn: lda #7
@v: sta ovy,x
 lda a3
 sta ovxs,x
 lda a2
 sta ovx,x
 jmp @c
@side: lda face
 bne @rt
 lda #$f9
 sta ovx,x
 lda ox,x
 sec
 sbc #18
 sta ox,x
 bcs @s2
 dec oxh,x
 jmp @s2
@rt: lda #7
 sta ovx,x
 lda ox,x
 clc
 adc #18
 sta ox,x
 bcc @s2
 inc oxh,x
@s2: lda a3
 sta ovys,x
 lda a2
 sta ovy,x
@c: dec a5
 beq @kick
 jmp @nx
@kick: lda #4
 sta kick
 lda weapon
 beq @r
 lda a4
 and #4
 beq @hk
 lda #$fb             ; straight down with the shotgun throws him up
 sta hvy
 lda #$40
 sta hvys
 rts
@hk: lda a4
 bne @r
 lda face
 beq @kl
 lda hvx
 sec
 sbc #1
 sta hvx
@r: rts
@kl: inc hvx
 rts
SPRD: .byte 0,$90,$70,$20,$e0
SPRE: .byte 0,0,$ff,1,$fe

; ================================================================ camera and scroll
camera:              ; looks ahead of him and slides over when he turns
 ldy look
 lda face
 bne @fr
 cpy #148
 bcs @k
 iny
 iny
 bne @k
@fr: cpy #106
 bcc @k
 dey
 dey
@k: sty look
 sec
 lda hxl
 sbc look
 sta a1
 lda hxh
 sbc #0
 sta a2
 bcs @p
 lda #0
 sta a1
 sta a2
@p: lda a2            ; right end
 cmp limh
 bcc @d
 lda limh
 sta a2
 lda #0
 sta a1
@d: sec
 lda a1
 sbc cxl
 sta a3
 lda a2
 sbc cxh
 bmi @lf
 bne @f4
 lda a3
 cmp #5
 bcc @m
@f4: lda #4
@m: clc
 adc cxl
 sta cxl
 bcc @r
 inc cxh
@r: rts
@lf: cmp #$ff
 bne @l4
 lda a3
 cmp #$fc
 bcs @l
@l4: lda #$fc
@l: clc
 adc cxl
 sta cxl
 bcs @r
 dec cxh
 rts

scroll:              ; keep 36 columns loaded, one new one a frame
 lda colh
 bne @r
 lda cxh
 sta a1
 lda cxl
 lsr a1
 ror
 lsr a1
 ror
 lsr a1
 ror                  ; first visible tile column
 sta a0
 clc
 adc #35
 cmp lcol
 beq @r
 bcc @back
 inc lcol
 lda lcol
 jmp mkcol
@back: sec           ; going left: the ring of 64 columns gives up its right end
 lda lcol
 sbc a0
 cmp #62
 bcc @r
 lda lcol
 sbc #64
 bcc @r
 dec lcol
 jmp mkcol
@r: rts

; ================================================================ who comes on stage: list = column, row, type (255 ends), sorted by column
spawn:
 lda spl
 sta ptr
 lda spr2
 sta ptr+1
 ldy #0
 lda (ptr),y
 cmp #255
 bne @have
 lda lift             ; the cage stops when everything that came is dead
 beq @r0
 ldx #9
@al: lda ot,x
 beq @al2
 cmp #6
 bcc @r0
@al2: dex
 bpl @al
 lda #1
 sta done
@r0: rts
@have: sta a4
 ldy lift
 beq @cam
 inc lt
 lda lt
 cmp #64
 bcc @r0
 lda #0
 sta lt
 sta a1
 lda a4
 asl
 asl
 asl
 asl
 ora #8
 sta a0
 ldy #0
 jmp @yes
@cam: ldy #0
 lda a4
 lsr
 lsr
 lsr
 lsr
 sta a1               ; page
 lda a4
 asl
 asl
 asl
 asl
 ora #8
 sta a0
 sec                  ; within 272 dots of the left edge?
 sbc cxl
 sta a2
 lda a1
 sbc cxh
 beq @yes
 bmi @yes
 cmp #1
 bne @r
 lda a2
 cmp #24
 bcs @r
@yes: ldx #0
@f: lda ot,x
 beq @got
 inx
 cpx #10
 bne @f
@r: rts
@got: ldy #2
 lda (ptr),y
 sta ot,x
 tay
 lda THP,y
 sta ohp,x
 lda a0
 sta ox,x
 lda a1
 sta oxh,x
 ldy #1
 lda (ptr),y
 asl
 asl
 asl
 asl
 clc
 adc #16
 sta oy,x
 lda #0
 sta oxs,x
 sta oys,x
 sta ovx,x
 sta ovxs,x
 sta ovy,x
 sta ovys,x
 sta ost,x
 sta ofr,x
 sta ofl,x
 sta odr,x
 txa
 asl
 asl
 asl
 sta otm,x
 clc
 lda spl
 adc #3
 sta spl
 bcc @r
 inc spr2
 rts
; types: 1 crawler 2 bloom 3 drone 4 warden 5 brute 6 medkit 7 shells 8 shotgun 9 - 10 shot 11 spit 12 drop 13 bit 14 puff
THP: .byte 0,2,3,1,4,30,1,1,1,1,1,1,1,1,1
THW: .byte 0,15,10,11,9,26,8,8,10,0,0,4,0,0,0
THH: .byte 0,20,28,18,34,52,12,12,12,0,0,6,0,0,0
TDM: .byte 0,8,7,7,9,14,0,0,0,0,0,7,0,0,0
TGR: .byte 0,$38,0,0,$38,$38,0,0,0,0,0,$18,$38,$30,0
TSN: .byte 0,3,3,3,8,11

; ================================================================ everybody else
objects:
 ldx #31
@l: lda ot,x
 beq @n
 stx o
 jsr one
 ldx o
@n: dex
 bpl @l
 rts
one:
 lda ofl,x
 beq @q30
 dec ofl,x
; left behind for good?
@q30:
 sec
 lda ox,x
 sbc cxl
 sta a0
 lda oxh,x
 sbc cxh
 beq @on
 cmp #1
 bne @lf
 lda a0
 cmp #40
 bcc @on
 bcs @gone
@lf: cmp #$ff
 bne @gone
 lda a0
 cmp #$d0
 bcs @on
@gone: lda #0
 sta ot,x
 rts
@on: lda oy,x
 cmp #228
 bcs @gone
 ldy ot,x
 lda HL-1,y
 sta fvec
 lda HH-1,y
 sta fvec+1
 jmp (fvec)
.py
H='crawl bloomh droneh warden brute item item item nil shot spit drop bit puff'.split()
emit('HL: .byte '+','.join('<'+h for h in H)); emit('HH: .byte '+','.join('>'+h for h in H))
.endpy
nil: rts

omove:               ; velocity into place; gravity by type
 ldy ot,x
 clc
 lda ovys,x
 adc TGR,y
 sta ovys,x
 bcc @q31
 inc ovy,x
@q31:
 clc
 lda ovys,x
 adc oys,x
 sta oys,x
 lda ovy,x
 adc oy,x
 sta oy,x
omovx: clc
 lda ovxs,x
 adc oxs,x
 sta oxs,x
 lda ovx,x
 bmi @l
 adc ox,x
 sta ox,x
 bcc @r
 inc oxh,x
@r: rts
@l: adc ox,x
 sta ox,x
 bcs @r
 dec oxh,x
 rts
; block under / at object X shifted by A dots (signed) sideways and Y dots up
oat: sta a0
 sty a2
 lda oy,x
 sec
 sbc a2
 sta a2
 lda a0
 bmi @l
 clc
 adc ox,x
 pha
 lda oxh,x
 adc #0
 sta a1
 pla
 jmp at
@l: clc
 adc ox,x
 pha
 lda oxh,x
 adc #$ff
 sta a1
 pla
 jmp at
oland:               ; stands on the ground -> Z clear
 lda ovy,x
 bmi @no
 lda #0
 tay
 jsr oat
 and #3
 beq @no
 lda oy,x
 and #$f0
 sta oy,x
 lda #0
 sta ovy,x
 sta ovys,x
 lda #1
 rts
@no: lda #0
 rts
; Z clear when the player is within A dots sideways; carry set = he is to the right. a0 = low distance
near: sta a3
 sec
 lda hxl
 sbc ox,x
 sta a0
 lda hxh
 sbc oxh,x
 bpl @pos
 eor #$ff
 bne @l0
 lda a0
 eor #$ff
 sta a0
 cmp a3
 bcs @l0
 clc
 lda #1
 rts
@l0: clc
 lda #0
 rts
@pos: bne @r0
 lda a0
 cmp a3
 bcs @r0
 sec
 lda #1
 rts
@r0: sec
 lda #0
 rts

; ---- crawler: walks its ledge, then runs at him
crawl:
 jsr omove
 jsr oland
 beq @fall
 lda ost,x
 bne @run
 lda #90
 jsr near
 beq @walk
 lda #0
 rol
 sta odr,x
 lda #1
 sta ost,x
 lda #8
 jsr sfx
 ldx o
 lda #$fe
 sta ovy,x
@walk: lda #$80
 ldy #0
 beq @sp
@run: lda gt
 and #31
 bne @k
 lda #200
 jsr near
 lda #0
 rol
 sta odr,x
@k: lda #$a0
 ldy #1
@sp: jsr ospeed
 lda #13              ; turn at walls and edges
 ldy odr,x
 bne @q32
 lda #$f3
@q32:
 sta a4
 ldy #8
 jsr oat
 lsr
 bcs @turn
 lda ost,x
 bne @fall
 lda a4
 ldy #$fc
 jsr oat
 and #3
 bne @fall
@turn: lda odr,x
 eor #1
 sta odr,x
@fall: lda gt
 lsr
 lsr
 ldy ost,x
 bne @q33
 lsr
@q33:
 and #3
 sta ofr,x
 jmp foe
ospeed:              ; A/Y = speed, sign from odr
 sta ovxs,x
 tya
 sta ovx,x
 lda odr,x
 bne @r
 sec
 lda #0
 sbc ovxs,x
 sta ovxs,x
 lda #0
 sbc ovx,x
 sta ovx,x
@r: rts

; ---- bloom: rooted, swells, spits an arc
bloomh:
 inc otm,x
 lda otm,x
 cmp #100
 bcc @q
 cmp #150
 bcs @z
 cmp #124
 bne @o
 lda #140
 jsr near
 beq @o
 lda #0
 rol
 sta odr,x
 jsr spitout
 ldx o
@o: lda #2
 bne @f
@z: lda #0
 sta otm,x
@q: cmp #84
 lda #0
 bcc @q34
 lda #1
@q34:
@f: sta ofr,x
 jmp foe
spitout:             ; X = who
 ldy #16
@f: lda ot,y
 beq @g
 iny
 cpy #22
 bne @f
 rts
@g: lda #11
 sta ot,y
 lda ox,x
 sta ox,y
 lda oxh,x
 sta oxh,y
 lda oy,x
 sec
 sbc #22
 sta oy,y
 lda #0
 sta oxs,y
 sta oys,y
 sta ovys,y
 sta ofr,y
 lda #90
 sta otm,y
 lda #1
 sta ohp,y
 lda #$fd
 sta ovy,y
 lda #$60
 sta ovxs,y
 lda odr,x
 bne @q35
 lda #$fe
 bne @q36
@q35:
 lda #1
@q36:
 sta ovx,y
 lda #9
 jsr sfx
 rts

; ---- drone: hangs in the air, then dives through him
droneh:
 inc otm,x
 lda ost,x
 bne @dive
 lda otm,x
 lsr
 lsr
 and #31
 tay
 lda WAVE,y
 sta ovys,x
 asl
 lda #0
 bcc @q37
 lda #$ff
@q37:
 sta ovy,x
 lda #0
 rol
 lda gt
 and #15
 bne @mv
 lda #110
 jsr near
 beq @mv
 lda #0
 rol
 sta odr,x
 lda #1
 sta ost,x
 lda #0
 sta otm,x
 lda #8
 jsr sfx
 ldx o
@mv: jsr omove
 jmp @fr
@dive: lda otm,x
 cmp #20              ; a moment to react
 bcc @sh
 lda #$c0
 ldy #1
 jsr ospeed
 lda hy
 sec
 sbc #14
 cmp oy,x
 lda #$c0
 ldy #0
 bcs @q38
 lda #$40
 ldy #$ff
@q38:
 sta ovys,x
 tya
 sta ovy,x
 jsr omove
 lda otm,x
 cmp #110
 bcc @fr
 lda #0
 sta ost,x
 sta otm,x
 sta ovx,x
 sta ovxs,x
@sh: 
@fr: lda gt
 lsr
 lsr
 and #3
 sta ofr,x
 jmp foe
.py
import math
emit('WAVE: .byte '+','.join(str(round(math.sin(i*math.pi/16)*96)&255) for i in range(32)))
.endpy

; ---- warden: a dead guard, walks, stops, aims, fires along the floor
warden:
 jsr omove
 jsr oland
 lda ost,x
 bne @aim
 inc otm,x
 lda #0
 sta a4
 lda #$70
 ldy #0
 jsr ospeed
 lda #10
 ldy odr,x
 bne @q39
 lda #$f6
@q39:
 sta a4
 ldy #8
 jsr oat
 lsr
 bcs @turn
 lda a4
 ldy #$fc
 jsr oat
 and #3
 bne @ok
@turn: lda odr,x
 eor #1
 sta odr,x
@ok: lda gt
 lsr
 lsr
 lsr
 and #3
 sta ofr,x
 lda otm,x
 cmp #70
 bcc @e
 lda #120
 jsr near
 beq @e
 lda #0
 rol
 sta odr,x
 lda #1
 sta ost,x
 lda #0
 sta otm,x
 sta ovx,x
 sta ovxs,x
@e: jmp foe
@aim: lda #4
 sta ofr,x
 inc otm,x
 lda otm,x
 cmp #34
 bne @a2
 jsr spitout
 lda ot-0,y
 lda #0
 sta ovy,y
 lda #12
 sta ohp,y            ; flies straight: no gravity while ohp > 1
 lda oy,y
 sec
 sbc #2
 sta oy,y
 lda ovx,y
 asl
 sta ovx,y
 ldx o
@a2: lda otm,x
 cmp #60
 bcc @e
 lda #0
 sta ost,x
 sta otm,x
 beq @e

; ---- brute: the big one at the end of a part. Walks, leaps, spits three; bleeds all over the place
brute:
 jsr omove
 jsr oland
 beq @air
 inc otm,x
 lda ost,x
 bne @st1
 lda #220
 jsr near
 lda #0
 rol
 sta odr,x
 lda #$a0
 ldy #0
 jsr ospeed
 lda gt
 lsr
 lsr
 lsr
 and #3
 sta ofr,x
 lda otm,x
 cmp #80
 bcc @e
 lda #0
 sta otm,x
 inc ost,x
 lda ohp,x
 lsr
 bcc @e
 lda #$fa             ; a leap
 sta ovy,x
 lda #$c0
 ldy #1
 jsr ospeed
 lda #11
 jsr sfx
 ldx o
 jmp @e
@st1: lda #0
 sta ovx,x
 sta ovxs,x
 lda #4
 sta ofr,x
 lda otm,x
 cmp #12
 bne @s2
 lda #10
 sta shk
@s2: cmp #30
 beq @sp
 cmp #42
 beq @sp
 cmp #54
 bne @s3
@sp: jsr spitout
 ldx o
@s3: lda otm,x
 cmp #76
 bcc @e
 lda #0
 sta otm,x
 sta ost,x
@air:
@e: jmp foe

; ---- things to pick up
item:
 lda gt
 lsr
 lsr
 lsr
 lsr
 and #1
 sta ofr,x
 jsr touch
 beq @r
 ldy ot,x
 lda #0
 sta ot,x
 cpy #6
 bne @a
 lda hp
 clc
 adc #25
 cmp #101
 bcc @q40
 lda #100
@q40:
 sta hp
 bne @s
@a: lda ammo
 clc
 adc #8
 cmp #100
 bcc @q41
 lda #99
@q41:
 sta ammo
 cpy #8
 bne @s
 lda #1
 sta hasscat
 sta weapon
@s: lda #7
 jsr sfx
@r: rts
; does object X touch him? Z clear = yes
touch:
 ldy ot,x
 lda THW,y
 clc
 adc #6
 sta a3
 sec
 lda hxl
 sbc ox,x
 sta a0
 lda hxh
 sbc oxh,x
 beq @p
 cmp #$ff
 bne @no
 lda a0
 eor #$ff
 sta a0
@p: lda a0
 cmp a3
 bcs @no
 lda oy,x             ; feet of one against the head of the other
 sec
 sbc THH,y
 cmp hy
 bcs @no
 lda hy
 sec
 sbc #28
 ldy dash
 beq @q42
 adc #14
@q42:
 cmp oy,x
 bcs @no
 lda #1
 rts
@no: lda #0
 rts

; ---- common end of every creature: touch, shots
foe:
 lda ofl,x
 cmp #3
 bcs @bul
 jsr touch
 beq @bul
 lda heat             ; full speed goes straight through the small ones
 cmp #40
 bcc @hurt
 ldy ot,x
 cpy #4
 bcs @hurt
 lda #9
 jmp wound
@hurt: ldy ot,x
 lda TDM,y
 jsr hurt
 ldx o
@bul: ldy #15
@l: lda ot,y
 cmp #10
 bne @n
 sty n
 sec
 lda ox,y
 sbc ox,x
 sta a0
 lda oxh,y
 sbc oxh,x
 beq @p
 cmp #$ff
 bne @n2
 lda a0
 eor #$ff
 sta a0
@p: lda oy,y
 sta a1
 ldy ot,x
 lda THW,y
 cmp a0
 bcc @n2
 lda oy,x
 clc
 adc #2
 cmp a1
 bcc @n2
 sec
 sbc THH,y
 cmp a1
 bcs @n2
 ldy n
 lda ox,y
 sta bxl
 lda oxh,y
 sta bxh
 lda oy,y
 sta by
 lda #0
 sta ot,y
 ldy n
 lda ofr,y            ; the pistol hits twice as hard as one pellet
 eor #1
 clc
 adc #1
 jsr wound
 ldx o
 lda ot,x
 beq @r
@n2: ldy n
@n: dey
 cpy #10
 bcs @l
@r: rts
wound:               ; A = strength, X = who
 sta a0
 lda #6
 sta ofl,x
 lda ohp,x
 sec
 sbc a0
 beq @kill
 bcc @kill
 sta ohp,x
 lda #2
 jsr sfx
 lda #3
 jmp gore
@kill: ldy ot,x
 lda #0
 sta ot,x
 inc kills
 lda ox,x
 sta bxl
 lda oxh,x
 sta bxh
 lda THH,y
 lsr
 sta a1
 lda oy,x
 sec
 sbc a1
 sta by
 sty n
 lda #3
 jsr sfx
 ldy n
 cpy #5
 bne @sm
 lda #40
 sta shk
 lda #11
 jsr sfx
 lda #1
 sta stage2
@sm: lda #6
 sta shk
 lda #2
 sta flsh
 jsr bits
 lda #10

; A drops of blood from bxl/bxh/by
gore: sta a5
 ldy #22
@f: lda ot,y
 cmp #13              ; bits stay, old drops make room
 beq @n
 lda #12
 sta ot,y
 jsr goret
 lda rnd
 and #31
 adc #20
 sta otm,y
 dec a5
 beq @r
@n: iny
 cpy #32
 bne @f
@r: ldx o
 rts
goret: lda bxl
 sta ox,y
 lda bxh
 sta oxh,y
 lda by
 sta oy,y
 jsr rand
 sta ovxs,y
 sta ofr,y
 and #3
 sec
 sbc #2
 sta ovx,y
 jsr rand
 sta ovys,y
 and #3
 eor #$fc
 sta ovy,y
 lda #0
 sta oxs,y
 sta oys,y
 rts
bits: lda #5
 sta a5
 ldy #22
@f: lda #13
 sta ot,y
 jsr goret
 lda ovy,y
 sec
 sbc #1
 sta ovy,y
 lda #90
 sta otm,y
 iny
 dec a5
 bne @f
 rts

; ---- shots
shot:
 dec otm,x
 beq shotdie
 jsr omove
 lda #0
 tay
 jsr oat
 sta a4
 lsr
 bcs @q43
 rts
@q43:
 lda a4
 and #8
 beq shotp
 jsr shatter
shotp: lda #14
 sta ot,x
 lda #8
 sta otm,x
 rts
shotdie: lda #0
 sta ot,x
 rts
shatter:             ; the block at ptr falls apart
 ldy #0
 lda (ptr),y
 tay
 lda MTB,y
 jsr change
 lda ptr              ; the other half of the pair goes with it
 eor #1
 sta ptr
 ldy #0
 lda (ptr),y
 tay
 lda MTF,y
 and #8
 beq @one
 lda MTB,y
 jsr change
@one: lda ptr
 and #$f0
 ora #8
 sta bxl
 lda ptr+1
 sec
 sbc #>MAP
 sta bxh
 lda ptr
 asl
 asl
 asl
 asl
 ora #8
 sta by
 lda #3
 jsr sfx
 lda #4
 sta shk
 stx a4
 jsr bits
 ldx a4
 rts
spit:
 dec otm,x
 beq shotdie
 lda ohp,x
 cmp #2
 bcc @g
 jsr omovx
 jmp @c
@g: jsr omove
@c: lda gt
 lsr
 lsr
 and #1
 sta ofr,x
 lda #0
 tay
 jsr oat
 lsr
 bcs shotp
 jsr touch
 beq @r
 lda #0
 sta ot,x
 lda #10
 jmp hurt
@r: rts
drop:
 dec otm,x
 beq shotdie
 jsr omove
 jmp splat
bit:
 dec otm,x
 beq shotdie
 jsr omove
 lda ovy,x
 bmi splatr
 jsr splat
 lda ot,x
 bne splatr
 lda #13              ; a bit bounces once
 sta ot,x
 lda oy,x
 and #$f0
 sec
 sbc #1
 sta oy,x
 lda #$fe
 sta ovy,x
 lda ohp,x
 eor #1
 sta ohp,x
 bne splatr
 lda #0
 sta ot,x
 rts
splat:               ; blood stays where it lands
 lda ovy,x
 bmi splatr
 lda #0
 tay
 jsr oat
 and #3
 beq splatr
 lda #0
 sta ot,x
 lda colh
 bne splatr
 ldy #0
 lda (ptr),y
 tay
 lda MTF,y
 and #8
 bne splatr
 lda MTB,y
 beq splatr
 jmp change
splatr: rts
puff: dec otm,x
 bne @q44
 lda #0
 sta ot,x
@q44:
 lda otm,x
 lsr
 lsr
 and #1
 sta ofr,x
 rts

; ================================================================ sprites
sdraw:
 lda #0
 sta oamp
; the marine: blinks while he cannot be hurt
 lda inv
 beq @h
 and #4
 bne @nohero
@h:
 sec
 lda hxl
 sbc cxl
 sta bxl
 lda hxh
 sbc cxh
 sta bxh
 lda hy
 sta by
 ldy pose
 lda HP_L,y
 sta ptr
 lda HP_H,y
 sta ptr+1
 ldy #0
 lda (ptr),y
 sta spb
 lda #0
 sta slotb
 lda heat             ; white hot at full speed
 cmp #40
 lda #0
 bcc @hp
 lda gt
 lsr
 and #2
@hp: sta fl
 lda face
 eor #1
 jsr meta1
; muzzle
 lda cool
 beq @nohero
 lda kick
 beq @nohero
 dec kick
@nohero:
 ldx #15              ; shots first, then creatures, then blood; the order turns so that a full line shares fairly
@l: stx o
 lda ot,x
 beq @n
 jsr drawo
@n: ldx o
 dex
 bpl @l
 lda gt
 and #15
 clc
 adc #16
 tax
 ldy #16
@l2: stx o
 sty n
 lda ot,x
 beq @n2
 jsr drawo
@n2: ldy n
 ldx o
 inx
 cpx #32
 bne @q45
 ldx #16
@q45:
 dey
 bne @l2
 ldx oamp
 beq @full
 lda #$f8
@c: sta OAM0,x
 inx
 inx
 inx
 inx
 bne @c
@full: rts
drawo:
 sec
 lda ox,x
 sbc cxl
 sta bxl
 lda oxh,x
 sbc cxh
 sta bxh
 lda oy,x
 sta by
 ldy ot,x
 cpy #12
 bcs @small
 cpy #10
 bcs @small
 lda OSL,y            ; bank slot -> tile bits
 sta slotb
 lda EFI,y
 clc
 adc ofr,x
 tay
 lda EP_L,y
 sta ptr
 lda EP_H,y
 sta ptr+1
 lda ofl,x
 lsr
 bcc @q46
 lda #2
 bne @q47
@q46:
 ldy ot,x
 lda OPL,y
@q47:
 sta fl
 lda odr,x
 jmp meta1
@small:              ; one sprite each, straight from the effects bank
 lda bxh
 bne @r
 lda bxl
 cmp #5
 bcc @r
 lda oy,x
 cmp #204
 bcs @r
 ldy oamp
 sec
 sbc #8
 sta OAM0,y
 lda bxl
 sbc #4
 sta OAM0+3,y
 lda ot,x
 sec
 sbc #10
 asl
 asl
 sta a0
 lda ofr,x
 and #3
 ora a0
 stx a0
 tax
 lda FXT,x
 sta OAM0+1,y
 lda FXA,x
 sta OAM0+2,y
 ldx a0
 tya
 clc
 adc #4
 bne @q48
 lda #252
@q48:
 sta oamp
@r: rts
.py
S={1:2,2:3,3:4,4:5,5:7,6:1,7:1,8:1}                      # type -> bank slot; the guard has 5 and 6, the big one a bank per picture in 7
tb=lambda s:(s&3)*64+(s>>2)
emit('OSL: .byte 0,'+','.join(str(tb(S[i])) for i in range(1,9))+',0')
emit('OPL=$A2D0')
emit('EFI: .byte 0,0,4,8,12,17,22,24,26,0')
fx=[(0,2),(1,2),(0,2),(1,2), (2,1),(3,1),(2,1),(3,1), (4,1),(5,1),(4,1),(6,1), (7,1),(8,1),(9,1),(10,1), (11,2),(12,2),(11,2),(12,2)]
emit('FXT: .byte '+','.join(str(64+2*t) for t,_ in fx)); emit('FXA: .byte '+','.join(str(a) for _,a in fx))
.endpy
; ptr = list (bank, count, then dx+64, dy, cell), bxl/bxh/by = place on screen, fl = palette, slotb = tile bits, A = 1 mirrored
meta1:
 sta mirr
 sec
 lda bxl
 sbc #64
 sta bxl
 bcs @q49
 dec bxh
@q49:
 ldy #0
 lda (ptr),y
 beq @nb
 ldx slotb
 cpx #193
 bne @nb
 sta spb+7
@nb: iny
 lda (ptr),y
 sta a5
 ldx oamp
@l: iny
 lda mirr
 bne @f
 lda (ptr),y
 bpl @x
@f: sec
 lda #120
 sbc (ptr),y
@x: clc
 adc bxl
 sta OAM0+3,x
 lda bxh
 adc #0
 bne @s2
 iny
 lda (ptr),y
 clc
 adc by
 cmp #208
 bcs @s1
 sta OAM0,x
 iny
 lda (ptr),y
 clc
 adc slotb
 sta OAM0+1,x
 lda mirr
 beq @q50
 lda #$40
@q50:
 ora fl
 sta OAM0+2,x
 txa
 clc
 adc #4
 tax
 beq @full
@e: dec a5
 bne @l
 stx oamp
 rts
@s2: iny
@s1: iny
 bne @e
@full: lda #252
 sta oamp
 rts

; ================================================================ readings: 3 rows of 32, sent by the picture interrupt
hudrows:
 lda gt
 and #3
 beq @q51
 rts
@q51:
 ldx #31
@c: lda SHT,x
 sta hudbuf,x
 lda #0
 sta hudbuf+32,x
 sta hudbuf+64,x
 dex
 bpl @c
 lda hp
 ldx #2
 jsr num
 lda ammo
 ldx #20
 jsr num
 lda hp               ; ten pieces of life
 lsr
 lsr
 lsr
 sta a0
 ldx #0
@b: lda #70
 cpx a0
 bcs @q52
 lda #69
@q52:
 sta hudbuf+38,x
 inx
 cpx #12
 bne @b
 lda heat             ; and how hot he runs
 lsr
 lsr
 sta a0
 ldx #0
@h: lda #72
 cpx a0
 bcs @z
 sta hudbuf+70,x
 inx
 cpx #12
 bne @h
@z: ldx #4
 ldy #4
 lda weapon
 beq @q53
 ldy #9
@q53:
@w: lda GNM,y
 sta hudbuf+57,x
 dey
 dex
 bpl @w
 rts
num: ldy #0           ; A at column X, three digits
@h: cmp #100
 bcc @t
 sbc #100
 iny
 bne @h
@t: jsr @put
 ldy #0
@d: cmp #10
 bcc @u
 sbc #10
 iny
 bne @d
@u: jsr @put
 tay
@put: pha
 tya
 asl
 adc #48
 sta hudbuf+32,x
 adc #1
 sta hudbuf+64,x
 inx
 pla
 rts
.py
C=lambda t:','.join(str(CH.index(c)) for c in t)
emit('SHT: .byte '+C('  ЗДОРОВЬЕ          ПАТРОНЫ      '.ljust(32)[:32])); emit('GNM: .byte '+C('ПИСТ.')+','+C('ДРОБ.'))
.endpy
sideend:
