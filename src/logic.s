; ================================================================ movement & collision
; circle radius 1.0 at mx,my in sector msec; slides along walls, crosses portals
mover:
 lda #4
 sta mcnt
 lda #0
 sta mhit
 sta doorw
@again:
 ldy msec
 ldx sSt,y
 lda sSt+1,y
 sta me
@p1:
 lda wTy,x
 cmp #1
 beq @n1
 jsr wdist
 lda ch
 beq @pen
 bpl @n1
@pen:
 jsr inext
 bcc @n1
 lda wTy,x
 cmp #2
 bcc @nd
 cmp #4
 beq @nd
 stx doorw
 inc doorw
@nd:
 inc mhit
 sec
 lda #0
 sbc cl
 sta cl
 lda #1
 sbc ch
 sta ch
 lda wAng,x
 beq @e
 cmp #64
 beq @n
 cmp #128
 beq @w
 cmp #192
 beq @s
; diagonal push
 stx mi
 tay
 lda cl
 sta t4
 lda ch
 sta t5
 tya
 pha
 lda SINT+64,y
 jsr smul16
 sec
 lda mxl
 sbc t2
 sta mxl
 lda mxh
 sbc t3
 sta mxh
 pla
 tay
 lda SINT,y
 jsr smul16
 sec
 lda myl
 sbc t2
 sta myl
 lda myh
 sbc t3
 sta myh
 ldx mi
 jmp @n1
@e: sec
 lda mxl
 sbc cl
 sta mxl
 lda mxh
 sbc ch
 sta mxh
 jmp @n1
@n: sec
 lda myl
 sbc cl
 sta myl
 lda myh
 sbc ch
 sta myh
 jmp @n1
@w: clc
 lda mxl
 adc cl
 sta mxl
 lda mxh
 adc ch
 sta mxh
 jmp @n1
@s: clc
 lda myl
 adc cl
 sta myl
 lda myh
 adc ch
 sta myh
@n1: inx
 cpx me
 bne @p1
; portals
 ldy msec
 ldx sSt,y
@p2: lda wTy,x
 cmp #1
 bne @n2
 jsr wdist
 lda ch
 bpl @n2
 jsr inext0
 bcc @n2
 lda wNb,x
 sta msec
 dec mcnt
 bne @again
 rts
@n2: inx
 cpx me
 bne @p2
 rts
; carry set if point lies within wall extent (margin 1 / margin 0). keeps X
inext:
 lda #1
 bne ine
inext0:
 lda #0
ine: sta t6
 lda wAng,x
 and #63
 bne @yes
 lda wAng,x
 and #64
 bne @h
 ldy wV0,x
 lda vY,y
 sta t4
 ldy wV1,x
 lda vY,y
 sta t5
 lda myh
 jmp @c
@h: ldy wV0,x
 lda vX,y
 sta t4
 ldy wV1,x
 lda vX,y
 sta t5
 lda mxh
@c: sta t7
 lda t4
 cmp t5
 bcc @o
 ldy t5
 sta t5
 sty t4
@o: lda t7          ; need t4-m <= p < t5+m
 clc
 adc t6
 cmp t4
 bcc @no
 lda t5
 clc
 adc t6
 sta t5
 lda t7
 cmp t5
 bcs @no
@yes: sec
 rts
@no: clc
 rts

; A = signed trig, speed in t4(lo) -> adds to accum: helper keeps result t2/t3
; ================================================================ player
SPD=67             ; push per TV frame in 1/2048 of a unit; with a loss of an eighth the top speed is 8 pushes
player:
 lda mok              ; a mouse turns the view, its buttons fire and swap guns
 beq @nom
 lda mdx
 sec
 sbc mlast
 sta t0
 and #$fe
 clc
 adc mlast
 sta mlast
 lda t0
 cmp #$80
 ror
 clc
 adc pang
 sta pang
 lda mbt
 and #$40
 asl
 ora pjoy
 sta pjoy
 lda mbo
 eor #$ff
 and mbt
 and #$80
 lsr
 lsr
 ora pjoyn
 sta pjoyn
 lda mbt
 sta mbo
@nom: ldx #3
 lda #0
@ca: sta acc,x
 sta sum,x
 dex
 bpl @ca
 lda pxl
 sta mxl
 lda pxh
 sta mxh
 lda pyl
 sta myl
 lda pyh
 sta myh
 lda psec
 sta msec
; turning (B held = strafe)
 bit pjoy
 bvs @strafe      ; B
 lda mok           ; with a mouse left and right are steps
 bne @strafe
 lda pjoy
 and #3
 bne @turn
 lda #0
 sta turnv
 beq @fwd
@turn: ldy dt           ; the longer the button is held the faster the turn, counted in TV frames
@tl: ldx turnv
 cpx #15
 bcs @tm
 inc turnv
@tm: lda pjoy
 lsr
 bcs @right
 lda paf
 adc TRL,x
 sta paf
 lda pang
 adc TRH,x
 jmp @ts
@right: lda paf
 sbc TRL,x
 sta paf
 lda pang
 sbc TRH,x
@ts: sta pang
 dey
 bne @tl
 beq @fwd
@strafe:
 lda pjoy
 and #3
 beq @fwd
 ldy pang
 lsr
 tya
 bcs @sr
 clc
 adc #64
 jmp @sg
@sr: sec
 sbc #64
@sg: jsr thrust
@fwd:
 lda pjoy
 and #12
 beq @still
 and #8
 beq @back
 lda pang
 jmp @go
@back: lda pang
 clc
 adc #128
@go: jsr thrust
 lda tick
 beq @nb
 inc bob
@nb: jmp @mv
@still: lda #0
 sta bob
@mv: ldy dt             ; one step of physics per TV frame since the last picture
@i: ldx #2
@ax: lda vel,x
 sta t2
 lda vel+1,x
 sta t3
 jsr asr3
 sec
 lda vel,x
 sbc t2
 sta t2
 lda vel+1,x
 sbc t3
 sta t3
 bne @nz              ; stop dead instead of creeping
 lda acc,x
 ora acc+1,x
 bne @nz
 lda t2
 cmp #8
 bcs @nz
 sta t3
 lda #0
 sta t2
 sta t3
@nz: clc
 lda t2
 adc acc,x
 sta vel,x
 lda t3
 adc acc+1,x
 sta vel+1,x
 clc
 lda sum,x
 adc vel,x
 sta sum,x
 lda sum+1,x
 adc vel+1,x
 sta sum+1,x
 dex
 dex
 bpl @ax
 dey
 bne @i
 ldx #2
@sh: lda sum,x
 sta t2
 lda sum+1,x
 sta t3
 jsr asr3
 lda t2
 sta sum,x
 lda t3
 sta sum+1,x
 dex
 dex
 bpl @sh
 clc
 lda mxl
 adc sum
 sta mxl
 lda mxh
 adc sum+1
 sta mxh
 clc
 lda myl
 adc sum+2
 sta myl
 lda myh
 adc sum+3
 sta myh
 jsr mover
 lda mhit             ; what a wall took from the step it takes from the speed: three times the difference
 beq @free
 sec
 lda mxl
 sbc pxl
 sta t2
 lda mxh
 sbc pxh
 sta t3
 ldx #0
 jsr lose
 sec
 lda myl
 sbc pyl
 sta t2
 lda myh
 sbc pyh
 sta t3
 ldx #2
 jsr lose
@free: lda mxl
 sta pxl
 lda mxh
 sta pxh
 lda myl
 sta pyl
 lda myh
 sta pyh
 lda msec
 sta psec
; doors
 ldx doorw
 beq @nodoor
 dex
 lda wTy,x
 cmp #3
 bne @open
 lda haskey
 bne @open
 lda msgT
 bne @nodoor
 lda #0
 jsr setmsg
 lda #5
 jsr sfx
 jmp @nodoor
@open: ldy wDr,x        ; start the leaf sliding
 lda dOn,y
 bne @nodoor
 lda #1
 sta dOn,y
 lda wTy,x
 cmp #5
 bne *+7
 lda #7
 jsr setmsg
 lda #4
 jsr sfx
@nodoor:
 ldx psec
 lda sEx,x
 sta exitf
 lda bosses       ; nobody leaves while the boss is alive
 beq @bdead
 lda exitf
 beq @nob
 lda #0
 sta exitf
 lda msgT
 bne @nob
 lda #6
 jsr setmsg
 jmp @nob
@bdead: lda fpsn         ; parts with a boss end with its death
 lsr
 bcc @nob
 inc endT
 lda endT
 cmp #60
 bcc @nob
 sta exitf
@nob: lda tick         ; weapons and timers run on the 20 Hz clock
 bne *+3
 rts
; weapon
 lda pjoyn
 and #$20
 beq @nsel
 lda hasscat
 beq @nsel
 lda weapon
 eor #1
 sta weapon
@nsel:
 lda fireT
 beq @can
 dec fireT
 rts
@can: lda pjoy
 bpl @noshot
 lda weapon
 asl
 clc
 adc #1            ; 1 or 3 cells
 sta t0
 lda ammo
 cmp t0
 bcc @dry
 sbc t0
 sta ammo
 lda weapon
 beq @w0
 lda #11
 sta fireT
 lda #1
 bne @ws
@w0: lda #6
 sta fireT
 lda #0
@ws: jsr sfx
 inc noise
 inc flash
 jmp hitscan
@dry: lda weapon
 beq @noshot
 lda ammo
 beq @noshot
 lda #0
 sta weapon
@noshot:
 lda ammo          ; blaster trickle charge: never stuck
 cmp #8
 bcs @r
 lda frames
 and #31
 bne @r
 inc ammo
@r: rts
.py
_t=[round(min(683,70+44*i)) for i in range(16)]
emit('TRL: .byte '+','.join(str(v&255) for v in _t)); emit('TRH: .byte '+','.join(str(v>>8) for v in _t))
.endpy
; thrust along angle A
thrust:
 pha
 tay
 lda #SPD
 sta t4
 lda #0
 sta t5
 lda SINT+64,y
 jsr smul16
 clc
 lda acc
 adc t2
 sta acc
 lda acc+1
 adc t3
 sta acc+1
 pla
 tay
 lda SINT,y
 jsr smul16
 clc
 lda acc+2
 adc t2
 sta acc+2
 lda acc+3
 adc t3
 sta acc+3
 rts

asr3: lda t3
 cmp #$80
 ror
 ror t2
 cmp #$80
 ror
 ror t2
 cmp #$80
 ror
 ror t2
 sta t3
 rts
lose: sec              ; t = step wanted - step made
 lda sum,x
 sbc t2
 sta t2
 lda sum+1,x
 sbc t3
 sta t3
 ldy #3
@l: sec
 lda vel,x
 sbc t2
 sta vel,x
 lda vel+1,x
 sbc t3
 sta vel+1,x
 dey
 bne @l
 rts
.ram acc,4
.ram sum,4
.wram paf            ; fraction of the view angle
.wram dt             ; TV frames the last picture took
.wram tacc
.wram tick           ; not 0: this picture also runs a step of the 20 Hz clock
.ram vel,4
.wram mdx            ; mouse travel, free running; left is up
.wram mlast
.wram mbt            ; buttons: 7 right, 6 left
.wram mbo
.wram mok            ; frames since the mouse last answered, counted down
.wram mb,4
; SNES mouse in the second port, read once a TV frame before the pads: any strobe empties its counters
mouse: bit split
 bmi @r
 lda #1
 sta $4016
 lsr
 sta $4016
 ldx #3
@b: lda #1
 sta mb,x
@l: lda $4017
 lsr
 rol mb,x
 bcc @l
 dex
 bpl @b
 lda mb+3
 bne @no
 lda mb+2
 and #15
 cmp #1
 bne @no
 lda #30
 sta mok
 lda mb+2
 sta mbt
 lda mb
 and #127
 cmp #41
 bcc *+4
 lda #40
 bit mb
 bmi @lf
 eor #$ff
 clc
 adc #1
@lf: clc
 adc mdx
 sta mdx
@r: rts
@no: lda mok
 beq @r
 dec mok
 rts

hitscan:
 ldx tgt
 cpx #255
 beq @r
 lda weapon
 bne @sc
 lda #2
 bne @dm
@sc: lda oHH,x
 cmp #36
 bcs @cl
 cmp #18
 bcs @md
 lda #3
 bne @dm
@md: lda #6
 bne @dm
@cl: lda #10
@dm: sta t0
 lda #6              ; a burst where the bullet went in
 sta bT
 lda oSx,x
 sta bX
 lda #0
 sta bK
 sec
 lda oHp,x
 sbc t0
 beq @die
 bcc @die
 sta oHp,x
 lda oKd,x
 cmp #2
 bcc @pain
 jsr rand
 cmp #90
 bcs @snd
@pain: lda #6
 sta oFrame,x
 lda #3
 sta oSt,x
 lda #5
 sta oTm,x
@snd: lda #2
 jmp sfx
@die: lda #9
 sta bT
 sta bK
 lda #4
 sta oSt,x
 lda #7
 sta oFrame,x
 lda #9
 sta oTm,x
 dec foes
 inc kills
 lda oKd,x
 cmp #4
 lda #3
 bcc @nbk
 dec bosses
 lda #11
@nbk:
 jsr sfx
@r: rts

; damage player by A
hurt:
 sta t0
 lda hurtT           ; one volley wounds once: a quarter of a second to get out of the way
 bne @r
 lda hp
 beq @r
 sec
 sbc t0
 bcs @k
 lda #0
@k: sta hp
 lda #5
 sta hurtT
 lda #6
 jmp sfx
@r: rts

; ================================================================ things
doorstep:                ; one unit per two pictures: leaf vertex moves toward its jamb
 lda frames
 and #1
 bne @x
 ldy #9
@d: lda dOn,y
 cmp #1
 bne @n
 ldx dVt,y
 lda vX,x
 cmp dTx,y
 beq @y
 bcc @xi
 dec vX,x
 bcs @n
@xi: inc vX,x
 bcc @n
@y: lda vY,x
 cmp dTy,y
 beq @done
 bcc @yi
 dec vY,x
 bcs @n
@yi: inc vY,x
 bcc @n
@done: lda #2
 sta dOn,y
 sty t0
 ldx #0
@w: lda wDr,x
 cmp t0
 bne @k
 lda #1
 sta wTy,x
@k: inx
 cpx nW
 bne @w
@n: dey
 bne @d
@x: rts

things:
 jsr doorstep
 lda #3
 ldx nlist        ; crowded picture: fewer walkers this time
 cpx #5
 bcc *+4
 lda #2
 cpx #7
 bcc *+4
 lda #1
 sta mvq
 ldx #0
@t: lda oTy,x
 cmp #255
 beq @n
 stx oi
 cmp #PLAYER
 beq @nx
 cmp #SIGN
 beq @nx
 cmp #PROJ
 beq @proj
 cmp #NE
 bcs @pick
 jsr enemy
 jmp @nx
@proj: jsr projectile
 jmp @nx
@pick: jsr pickup
@nx: ldx oi
@n: inx
 cpx nO
 bne @t
 lda #0
 sta noise
 rts

; carry set if object X within ~1.5 of player
near:
 sec
 lda oXl,x
 sbc pxl
 tay
 lda oXh,x
 sbc pxh
 jsr @a
 bcc @r
 sec
 lda oYl,x
 sbc pyl
 tay
 lda oYh,x
 sbc pyh
@a: beq @y
 cmp #$ff
 beq @y
 cmp #1
 bne @m
 cpy #128
 bcc @y
@m: cmp #$fe
 bne @no
 cpy #128
 bcs @y
@no: clc
@r: rts
@y: sec
 rts

pickup:
 lda oVis,x
 beq @r
 jsr near
 bcc @r
 lda oTy,x
 cmp #NE
 bne @1
 lda hp
 cmp #100
 bcs @r
 adc #25
 cmp #100
 bcc @h
 lda #100
@h: sta hp
 lda #1
 bne @got
@1: cmp #NE+1
 bne @2
 lda ammo
 cmp #99
 bcs @r
 adc #20
 cmp #99
 bcc @a
 lda #99
@a: sta ammo
 lda #2
 bne @got
@2: cmp #NE+2
 bne @3
 lda #1
 sta haskey
 lda #3
 bne @got
@3: lda #1
 sta hasscat
 sta weapon
 clc
 lda ammo
 adc #20
 cmp #99
 bcc @b
 lda #99
@b: sta ammo
 lda #4
@got: pha
 jsr setmsg
 pla
 cmp #3
 lda #7
 bcc *+4
 lda #12
 jsr sfx
 lda #3
 sta pickT
 ldx oi
 lda #255
 sta oTy,x
@r: rts

projectile:
 lda oVis,x
 cmp #255
 beq @r
 jsr near1
 bcc @fly
 jsr kill
 lda #9
 jmp hurt
@fly:
 jsr loadm
 ldy #0
 lda oVx,x
 bpl *+3
 dey
 clc
 adc mxl
 sta mxl
 tya
 adc mxh
 sta mxh
 ldy #0
 lda oVy,x
 bpl *+3
 dey
 clc
 adc myl
 sta myl
 tya
 adc myh
 sta myh
 jsr mover
 ldx oi
 lda mhit
 bne kill
 jmp storem
@r: rts
kill: ldx oi
 lda #255
 sta oTy,x
 rts
near1:
 sec
 lda oXl,x
 sbc pxl
 lda oXh,x
 sbc pxh
 beq @y
 cmp #$ff
 bne @n
@y: sec
 lda oYl,x
 sbc pyl
 lda oYh,x
 sbc pyh
 beq @s
 cmp #$ff
 beq @s
@n: clc
 rts
@s: sec
 rts
loadm:
 lda oXl,x
 sta mxl
 lda oXh,x
 sta mxh
 lda oYl,x
 sta myl
 lda oYh,x
 sta myh
 lda oSec,x
 sta msec
 rts
storem:
 lda mxl
 sta oXl,x
 lda mxh
 sta oXh,x
 lda myl
 sta oYl,x
 lda myh
 sta oYh,x
 lda msec
 sta oSec,x
 rts

ESPD: .byte 60,64,72,120,80,56,70,0,0,84,96
ECOOL: .byte 30,34,26,8,12,16,8,0,0,10,9
EPOW: .byte 4,7,8,7,12,13,15,0,0,13,15
enemy:
 lda oSt,x
 beq @idle
 cmp #4
 bne @alive
 lda oTm,x        ; falling, one frame per two pictures, then flat
 beq @r0
 dec oTm,x
 lda oTm,x
 clc
 adc #1
 lsr
 sta t0
 sec
 lda #11
 sbc t0
 sta oFrame,x
@r0: rts
@idle:
 lda oVis,x
 beq @r
 lda noise
 bne @wake
 lda oVis,x
 cmp #2
 bne @r
 lda oHH,x
 cmp #9
 bcc @r
@wake: lda #1
 sta oSt,x
 lda #18
 sta oTm,x
 lda oKd,x
 cmp #4
 lda #8
 bcc @wk
 lda #SGBOSS         ; the hall hears it
 jsr song
 lda #11
@wk: jmp sfx
@r: rts
@alive:
 cmp #2
 beq @attack
 cmp #3
 bne @chase
 dec oTm,x
 bne @r
 lda #1
 sta oSt,x
 lda #6
 sta oTm,x
 rts
@attack:
 ldy #4
 lda oTm,x
 cmp #7
 bcs @af
 iny
@af: tya
 sta oFrame,x
 dec oTm,x
 beq @adone
 lda oTm,x
 cmp #5
 bne @r
 lda oVis,x
 cmp #2
 bne @r
 jsr aimdir
 ldy oKd,x
 cpy #2
 beq @spit
 cpy #4
 bcs @spit
 cpy #3
 beq @bite
 lda #9           ; soldiers: hitscan, surer up close
 jsr sfx
 ldx oi
 jsr rand
 lsr
 sta t0
 lda oHH,x
 cmp #60
 bcc @hs
 lda #60
@hs: asl
 cmp t0
 bcc @r2
@hit: ldy oKd,x
 lda EPOW,y
 jmp hurt
@bite: lda oHH,x
 cmp #66
 bcs @hit
 rts
@spit: lda oHH,x
 cmp #60
 bcs @hit
 lda oDir,x
 jsr spawn
 lda oKd,x
 cmp #5
 bcc @r2
 lda oDir,x
 clc
 adc #8
 jsr spawn
 lda oDir,x
 sec
 sbc #8
 jmp spawn
@r2: rts
@adone:
 lda #1
 sta oSt,x
 ldy oKd,x
 jsr rand
 and #15
 clc
 adc ECOOL,y
 sta oTm,x
 rts
@chase:
 lda frames
 lsr
 and #3
 sta oFrame,x
 lda oVx,x         ; detour timer
 beq @see
 dec oVx,x
 jmp @tm
@see: lda oVis,x
 cmp #2
 bne @tm
 jsr aimdir
@tm: lda oTm,x
 beq @ready
 dec oTm,x
 jmp @walk
@ready: lda oVis,x
 cmp #2
 bne @walk
 lda oTy,x
 eor #3
 cmp #1
 lda oHH,x
 bcs @rg
 cmp #66          ; the worm has to touch you
 bcc @walk
 bcs @go
@rg: cmp #7
 bcc @walk
@go:
 jsr rand
 cmp #90
 bcs @walk
 lda #2
 sta oSt,x
 lda #11
 sta oTm,x
 rts
@walk:
 lda oXh,x           ; closer than two units nothing can be drawn or hit: it backs off at once
 sec
 sbc pxh
 clc
 adc #2
 cmp #4
 bcs @w0
 and #2
 sta t0
 lda oYh,x
 sec
 sbc pyh
 clc
 adc #2
 cmp #4
 bcs @w0
 lsr
 ora t0
 tay
 lda AWAY,y
 sta oDir,x
 lda #6
 sta oVx,x
 jmp @w3
@w0: lda oVis,x
 cmp #2
 bne @w2
 lda oTy,x
 eor #3
 cmp #1
 lda oHH,x
 bcs @w1
 cmp #80
 bcs @r2
 bcc @w2
@w1: cmp #54
 bcs @r2
@w2: lda oHold,x        ; the line is full: stand and shoot, let the others come first
 beq @w5
 lda oHH,x
 cmp #20
 bcc @w5
 lda #0
 sta oFrame,x
 rts
@w5: txa              ; seen monsters step every 2nd picture, unseen every 4th
 eor frames
 ldy oVis,x
 beq @w4
 and #1
 beq @w3
 rts
@w4: and #3
 bne @r2
@w3:
 lda mvq           ; at most 3 walkers per picture keeps the frame budget
 beq @r2
 dec mvq
 jsr loadm
 ldy oKd,x
 lda ESPD,y
 sta t4
 lda #0
 sta t5
 ldy oDir,x
 lda SINT+64,y
 jsr smul16
 clc
 lda mxl
 adc t2
 sta mxl
 lda mxh
 adc t3
 sta mxh
 ldx oi
 ldy oDir,x
 lda SINT,y
 jsr smul16
 clc
 lda myl
 adc t2
 sta myl
 lda myh
 adc t3
 sta myh
 jsr mover
 ldx oi
 jsr storem
 lda mhit
 beq @r3
 jsr rand
 and #127
 clc
 adc oDir,x
 sec
 sbc #64
 sta oDir,x
 lda #14
 sta oVx,x
@r3: rts
AWAY: .byte 160,96,224,32
; direction from object X to player using its screen position
aimdir:
 lda oDir2,x
 bne @r
 ldy oSx,x
 lda pang
 sec
 sbc ATANT,y
 clc
 adc #128
 sta oDir,x
@r: rts
; projectile from object X heading A
spawn:
 sta t6
 ldy nO
 dey
@f: lda oTy,y
 cmp #255
 beq @ok
 dey
 cpy projbase
 bcs @f
 ldx oi
 rts
@ok:
 lda #PROJ
 sta oTy,y
 lda #0
 sta oVis,y
 sta oSt,y
 lda oXl,x
 sta oXl,y
 lda oXh,x
 sta oXh,y
 lda oYl,x
 sta oYl,y
 lda oYh,x
 sta oYh,y
 lda oSec,x
 sta oSec,y
 ldx t6
 lda SINT+64,x
 sta oVx,y
 lda SINT,x
 sta oVy,y
 lda #9
 jsr sfx
 ldx oi
 rts
.ram projbase

; ================================================================ HUD
drawgun:
 lda bob
 lsr
 and #7
 tay
 lda BOBT,y
 clc
 adc #64
 clc
 adc cshl
 sta sBl          ; 128-64 + bob + view offset
 lda weapon
 beq @p
 ldy fireT
 lda GF1,y
 bne @g
@p: ldy fireT
 lda GF0,y
@g: ldy #0
 sty t0
 ldy #8
 jsr metaptr
 ldx gslot
 sta sprbank,x
 lda bob          ; the gun dips as you step
 and #4
 lsr
 lsr
 adc #178
 sta sFt
 ldy #2
 ldx oamp
@l: lda (ptr),y
 clc
 adc sBl
 sta t1
 iny
 lda (ptr),y
 clc
 adc sFt
 sta t2
 iny
 lda (ptr),y
 ora gbase
 iny
 bit oamsel
 bmi @o1
 sta OAM0+1,x
 lda t2
 sta OAM0,x
 lda t1
 sta OAM0+3,x
 lda #0
 sta OAM0+2,x
 beq @n
@o1: sta OAM1+1,x
 lda t2
 sta OAM1,x
 lda t1
 sta OAM1+3,x
 lda #0
 sta OAM1+2,x
@n: inx
 inx
 inx
 inx
 dec sN
 bne @l
 stx oamp
 lda #$81
 sta PA
 rts
GF0: .byte 0,0,0,2,2,1,1
GF1: .byte 3,5,5,6,6,7,7,7,6,5,4,4
BOBT: .byte 0,1,2,1,0,255,254,255
; crosshair + hide unused sprites
oamclear:            ; hide the sprites this picture does not use
 ldx oamp
 beq @r
 lda #$f8
 bit oamsel
 bmi @l1
@l0: sta OAM0,x
 inx
 inx
 inx
 inx
 bne @l0
@r: rts
@l1: sta OAM1,x
 inx
 inx
 inx
 inx
 bne @l1
 rts

; A value, X column: 2/3 big digits
big3:
 ldy #0
@h: cmp #100
 bcc @t
 sbc #100
 iny
 bne @h
@t: jsr dig
big2:
 ldy #0
@h: cmp #10
 bcc @u
 sbc #10
 iny
 bne @h
@u: jsr dig
 tay
dig: pha
 tya
 asl
 adc #48
 sta hudbuf+32,x
 adc #1
 sta hudbuf+64,x
 inx
 pla
 rts
hud:
 ldx #3
 lda hp
 jsr big3
 ldx #18
 lda ammo
 jsr big2
 ldx #23
 lda foes
 jsr big2
; vitals bar
 lda hp
 lsr
 lsr
 lsr
 sta t0
 ldx #0
@b: lda #70
 cpx t0
 bcs @o
 lda #69
@o: sta hudbuf+39,x
 inx
 cpx #9
 bne @b
 lda haskey
 beq @nk
 lda #71
@nk: sta hudbuf+60
 lda msgT
 beq hudx
 dec msgT
 bne hudx
 lda #5
setmsg:             ; A = message id
 tay
 lda MSGL,y
 sta ptr
 lda MSGH,y
 sta ptr+1
 ldy #31
@c: lda (ptr),y
 sta hudbuf,y
 dey
 bpl @c
 lda #45
 sta msgT
hudx: rts
.py
M=['НУЖЕН ЖЕЛТЫЙ КЛЮЧ','АПТЕЧКА: 25','ПАТРОНЫ: 20','ЖЕЛТЫЙ КЛЮЧ','ДРОБОВИК! СМЕНА: СЕЛЕКТ','','СНАЧАЛА УБЕЙ БОССА','СЕКРЕТ НАЙДЕН']
for i,m in enumerate(M):
    t=m.center(32) if i!=5 else '  ЗДОРОВЬЕ        ПАТР ВРАГ КЛЮЧ'
    assert len(t)==32
    emit(f'MSG{i}: .byte '+','.join(str(CH.index(c)) for c in t))
emit('MSGL: .byte '+','.join(f'<MSG{i}' for i in range(8))); emit('MSGH: .byte '+','.join(f'>MSG{i}' for i in range(8)))
.endpy

; ================================================================ coloured doors, light, blood
.wram cDoor,32       ; door type shown in each screen column
.wram dtyp           ; nearest door type of this picture
.wram dshow
.wram dprev,2
.wram ab,96          ; attribute bytes of both picture buffers
.wram bo
.wram pbase,16
.wram pbuf,16
.wram flash
.wram bT
.wram bX
.wram bK
.wram t9
doorattr: ldy curbuf
 lda dtyp
 sta dshow
 ora dprev,y
 beq @r
 lda dtyp
 sta dprev,y
 lda BUFO,y
 sta bo
 tax
 ldy #0
@b: lda ABASE,y
 sta ab,x
 inx
 iny
 cpy #48
 bne @b
 lda dtyp
 beq @r
 ldx #30
@p: lda cDoor,x
 beq @np
 lda cDoor+1,x
 beq @np
 lda colR,x
 cmp colR+1,x
 bcs *+5
 lda colR+1,x
 sec                  ; stored rows count from three above the view
 sbc #6
 bcs *+4
 lda #0
 sta t9
 lsr
 lsr
 cmp #5
 bcs @np
 tay
 iny
 jsr cell             ; the partly covered cell: above the horizon the ceiling keeps its colour there
 lda t9
 bne @k
@c: sty t9
 lda #11
 sec
 sbc t9
 tay
 jsr cell
 ldy t9
@k: iny
 cpy #6
 bcs @np
 jsr cell
 jmp @c
@np: dex
 dex
 bpl @p
 ldx #31
 lda #0
@z: sta cDoor,x
 dex
 bpl @z
 sta dtyp
@r: rts
cell: sty t0          ; screen cell row Y, column pair X -> palette 3
 txa
 lsr
 lsr
 ora ROW8,y
 clc
 adc bo
 sta t1
 tya
 and #1
 sta t2
 txa
 and #2
 ora t2
 tay
 lda MASK,y
 ldy t1
 ora ab,y
 sta ab,y
 ldy t0
 rts
BUFO: .byte 0,48
MASK: .byte $03,$30,$0c,$c0
ROW8: .byte 0,0,8,8,16,16,24,24,32,32,40,40
ABASE: .byte 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0
 .byte $55,$55,$55,$55,$55,$55,$55,$55,$55,$55,$55,$55,$55,$55,$55,$55,$a5,$a5,$a5,$a5,$a5,$a5,$a5,$a5
; blanking interrupt: door colours go to the hidden picture with its first half, the palette changes at the flip. Touches no shared zero page
extras: lda upst
 beq @r
 cmp #1
 beq @pal
 lda shownt
 eor #1
 asl
 asl
 ora #$23
 sta $2006
 lda #$c0
 sta $2006
 ldx #0
 lda upbuf
 beq *+4
 ldx #48
 ldy #12
@a: lda ab,x
 sta $2007
 lda ab+1,x
 sta $2007
 lda ab+2,x
 sta $2007
 lda ab+3,x
 sta $2007
 txa
 clc
 adc #4
 tax
 dey
 bne @a
 rts
@pal: lda #$3f
 sta $2006
 ldx #0
 stx $2006
@q: lda pbuf,x
 sta $2007
 inx
 cpx #16
 bne @q
@r: rts
; blood drops on the crosshair's heels, then the colours of this picture
blood: lda bT
 beq fxpal
 dec bT
 lda #9
 sec
 sbc bT
 ldy bK
 bne *+5
 sec
 sbc #3
 sta t0               ; age 1..9
 ldy #5
 ldx oamp
@d: lda t0
 lsr
 clc
 adc #0
 sta t1
 lda #0
 clc
@mx: adc DXT,y        ; x = start + speed * age
 dec t1
 bpl @mx
 clc
 adc bX
 sbc #3
 sta t2
 lda t0
 sta t1
 lda #0
 clc
@my: adc DYT,y
 clc
 dec t1
 bne @my
 sta t3
 lda t0
 asl
 adc t0
 adc t3
 adc #84
 sta t3               ; y = chest + speed * age + fall
 lda #61
 cpy #2
 bcs *+4
 lda #63
 bit oamsel
 bmi @o
 sta OAM0+1,x
 lda t3
 sta OAM0,x
 lda t2
 sta OAM0+3,x
 lda #3
 sta OAM0+2,x
 bne @n
@o: sta OAM1+1,x
 lda t3
 sta OAM1,x
 lda t2
 sta OAM1+3,x
 lda #3
 sta OAM1+2,x
@n: inx
 inx
 inx
 inx
 dey
 bpl @d
 stx oamp
fxpal: ldx #15
@c: lda pbase,x
 sta pbuf,x
 dex
 bpl @c
 lda flash
 beq @lamp
 ldy #$10
 bne @ap
@lamp: lda fpsn
 asl
 asl
 asl
 adc psec
 and #31
 tay
 lda LAMP,y
 beq @door
 lda frames
 lsr
 lsr
 and #15
 tay
 lda FLK,y
 beq @door
 ldy #$f0
@ap: sty t0
 ldx #7
@l: lda pbase,x
 cmp #$0f
 beq @k
 cmp #$2d
 beq @k
 cmp #$10             ; a failing lamp only takes the bright shades away
 bcs *+6
 ldy t0
 bmi @k
 clc
 adc t0
 cmp #$40
 bcc *+4
 lda #$0f
 sta pbuf,x
@k: dex
 bpl @l
@door: lda #0
 sta flash
 lda pbuf+1
 sta pbuf+13
 lda dshow
 beq @r
 cmp #2
 beq @st
 tay
 lda frames           ; the locked door and the exit pulse
 and #4
 beq @st2
 tya
 clc
 adc #2
 tay
 bne @s
@st2: tya
@st: tay
@s: lda DC2-2,y
 sta pbuf+14
 lda DC3-2,y
 sta pbuf+15
@r: rts
DC2: .byte $01,$17,$0a,$28,$2a
DC3: .byte $21,$28,$2a,$38,$3a
DXT: .byte 2,254,4,252,1,255
DYT: .byte 252,253,253,251,249,254
LAMP: .byte 0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,1,0
FLK: .byte 0,0,0,0,0,0,0,1,0,1,1,1,0,0,0,0
