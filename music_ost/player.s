; ================================================================ NOOM music player, one copy at $8000 of every music bank
; $8000 mu_tick : once per TV frame, bank mapped at $8000          $8003 mu_init : A = song inside this bank, $80+ = silence
; $8006 mu_redo : forces every register back (after speech or anything else that wrote to the chip behind our back)
; reads fxp (<>0: an effect owns pulse 1 + noise) and dfx (<>0: frames an effect's delta sample still needs; counted down here)
; voice A = lead, $4004-4007; voice B = second, $4000-4003; bass $4008-400B; drums = noise + DPCM + triangle dive
.org $8000
 jmp mu_tick
 jmp mu_init
 jmp mu_redo
.zp mu_sA,2      ; pattern of the bar: A, B, bass, drums
.zp mu_sB,2
.zp mu_sT,2
.zp mu_sD,2
.zp mu_eA,2      ; envelope: ready $4000 bytes
.zp mu_eB,2
.zp mu_bA,2      ; bend list
.zp mu_bB,2
.zp mu_bT,2
.zp mu_nP,2      ; noise list
.zp mu_oP,2      ; order row
.zp mu_t,2
.wram mu_on
.wram mu_fxw
.wram mu_tk      ; frames left in the step
.wram mu_sl      ; steps left in the bar
.wram mu_sn      ; steps per bar
.wram mu_gi      ; groove position, start, end
.wram mu_gs
.wram mu_ge
.wram mu_ko      ; drum kit
.wram mu_di
.wram mu_ni
.wram mu_nm
.wram mu_ki
.wram mu_c
.wram mu_v
.wram mu_d
.wram mu_n
.wram mu_sh,15   ; what the music wants in $4000-$400E
.py
F='cn du ix no in ni na at of t ei el eo pi ps pe pl bo bi dt vb ow'.split()   # X = 0, 2, 4 picks voice A, B, bass; same stride as the pointers
for i in range(0,len(F),2):
    for v in 'ABT':
        for f in F[i:i+2]: emit(f'.wram mu_{v}{f}')
.endpy
mu_init:
 sta mu_on
 tax
 lda #$0f
 sta $4015
 ldy #8
 sty $4001
 sty $4005
 sty $400F
 lda #MU_LO
 sta $4011
 ldy #14
 lda #0
 sta mu_sl
 sta mu_ki
 sta mu_ni
@z: sta mu_sh,y
 dey
 bpl @z
 lda #$f0
 sta mu_sh
 sta mu_sh+4
 sta mu_sh+12
 lda #<MU_Z
 sta mu_nP
 lda #>MU_Z
 sta mu_nP+1
 lda #$ff
 sta mu_sh+14
 sta mu_Ano
 sta mu_Bno
 sta mu_Tno
 sta mu_Ain
 sta mu_Bin
 lda #1
 sta mu_tk
 txa
 bmi mu_hush
 lda MU_SO,x
 sta mu_oP
 lda MU_SP,x
 sta mu_oP+1
 lda MU_GS,x
 sta mu_gs
 sta mu_gi
 lda MU_GE,x
 sta mu_ge
 lda MU_ST,x
 sta mu_sn
 lda MU_KO,x
 sta mu_ko
 rts
mu_hush:
 lda #$80
 sta mu_on
 sta $4008
 lda #$30
 sta $4004
 sta mu_sh
 sta mu_sh+12
 ldx fxp
 bne @r
 sta $4000
 sta $400C
@r: rts
mu_redo:
 lda #8
 sta $4001
 sta $4005
 sta $400F
 ldx #11
@a: cpx #9
 beq @s
 cpx #5
 beq @s
 lda mu_sh,x
 sta $4000,x
@s: dex
 cpx #3
 bne @a
 stx mu_fxw       ; pulse 1 and noise return with the next tick
 rts
mu_tick:
 lda dfx
 beq *+5
 dec dfx
 lda fxp
 beq @free
 sta mu_fxw
 bne @go
@free: lda mu_fxw ; the effect is over: give pulse 1 and noise back
 beq @go
 lda #0
 sta mu_fxw
 lda #8
 sta $4001
 lda mu_sh+12
 sta $400C
 lda mu_sh+14
 sta $400E
 lda mu_sh
 sta $4000
 lda mu_sh+2
 sta $4002
 lda mu_sh+3
 sta $4003
@go: lda mu_on
 bmi mu_ret
 dec mu_tk
 beq mu_step
 jmp mu_frame
mu_ret: rts
mu_stop: jmp mu_hush
; ---------------------------------------------------------------- a new step
mu_step:
 ldx mu_gi
 lda MU_GR,x
 sta mu_tk
 inx
 cpx mu_ge
 bcc *+5
 ldx mu_gs
 stx mu_gi
 dec mu_sl
 bmi @row
 jmp mu_vA
@row: ldy #0           ; next bar
 lda (mu_oP),y
 bmi @bar
 beq @loop
 lsr
 beq mu_stop
 iny                 ; 2: tempo and metre
 lda (mu_oP),y
 sta mu_gs
 tax
 iny
 lda (mu_oP),y
 sta mu_ge
 iny
 lda (mu_oP),y
 sta mu_sn
 lda MU_GR,x         ; the new groove starts with this very step
 sta mu_tk
 inx
 cpx mu_ge
 bcc *+5
 ldx mu_gs
 stx mu_gi
 lda #4
 jsr mu_adv
 bne @row
@loop: iny
 lda (mu_oP),y
 tax
 iny
 lda (mu_oP),y
 sta mu_oP+1
 stx mu_oP
 jmp @row
@bar:
.py
for i,v in enumerate('ABTD'):
    emit(f'''{' iny' if i else ''}
{' lda (mu_oP),y' if i else ''}
 sta mu_s{v}+1
 iny
 lda (mu_oP),y
 sta mu_s{v}''')
.endpy
 iny
 lda (mu_oP),y
 sta mu_Ani
 iny
 lda (mu_oP),y
 sta mu_Bni
 lda #10
 jsr mu_adv
 ldx #0
 stx mu_Aix
 stx mu_Bix
 stx mu_Tix
 stx mu_Ana
 stx mu_Bna
 stx mu_di
 inx
 stx mu_Acn
 stx mu_Bcn
 stx mu_Tcn
 ldx mu_sn
 dex
 stx mu_sl
mu_vA: ldx #4
@l: jsr mu_stp
 dex
 dex
 bpl @l
mu_vD: lda mu_di
 inc mu_di
 lsr
 tay
 lda (mu_sD),y
 bcs @lo
 lsr
 lsr
 lsr
 lsr
@lo: and #15
 beq mu_frame
 clc
 adc mu_ko
 tay
 ldx MU_KT,y
 lda MU_NL,x
 sta mu_nP
 lda MU_NH,x
 sta mu_nP+1
 lda MU_NM,x
 sta mu_nm
 lda #0
 sta mu_ni
 lda MU_DK,x
 beq *+5
 sta mu_ki
 ldy MU_DS,x
 bmi mu_frame
 lda dfx             ; an effect's sample is playing: the drum keeps noise and dive only
 bne mu_frame
 lda #$0f
 sta $4015
 lda MU_DR,x
 sta $4010
 lda #MU_LO
 sta $4011
 lda MU_SA,y
 sta $4012
 lda MU_SN,y
 sta $4013
 lda #$1f
 sta $4015
; ---------------------------------------------------------------- every frame
mu_frame:
.py
def commit(v,r,fx):
    q=' ldx fxp\n bne *+5\n' if fx else ''
    emit(f'''
mu_f{v}: ldy mu_{v}no
 bmi @o
 ldy mu_{v}ei
 lda (mu_e{v}),y
 ldx #{0 if v=='A' else 2}
 jsr mu_voc
 lda mu_c
 cmp mu_sh+{r}
 beq @p
 sta mu_sh+{r}
{q} sta $400{r}
@p: lda mu_t
 cmp mu_sh+{r+2}
 beq @h
 sta mu_sh+{r+2}
{q} sta $400{r+2}
@h: lda mu_t+1
 cmp mu_sh+{r+3}
 beq @x
 sta mu_sh+{r+3}
{q} sta $400{r+3}
 jmp @x
@o: lda #$30
 cmp mu_sh+{r}
 beq @x
 sta mu_sh+{r}
{q} sta $400{r}
@x:''')
commit('A',4,False); commit('B',0,True)
.endpy
mu_fT: ldy mu_ki       ; a drum dives through the triangle first
 beq @bass
 inc mu_ki
 lda MU_KL,y
 sta mu_t
 lda MU_KH,y
 bpl @hit
 lda #0
 sta mu_ki
@bass: ldy mu_Tno
 bpl @on
 lda #$80
 bne @g
@on: ldx #4
 lda mu_Tbo
 beq *+5
 jsr mu_bend
 ldy mu_Tno
 jsr mu_per
@hit: tax
 lda mu_t
 cmp mu_sh+10
 beq @h
 sta mu_sh+10
 sta $400A
@h: cpx mu_sh+11
 beq @o
 stx mu_sh+11
 stx $400B
@o: lda #$ff
@g: cmp mu_sh+8
 beq mu_fN
 sta mu_sh+8
 sta $4008
mu_fN: ldy mu_ni
 lda (mu_nP),y
 beq @q
 inc mu_ni
 tay
 and #15
 ora mu_nm
 cmp mu_sh+14
 php
 sta mu_sh+14
 tya
 lsr
 lsr
 lsr
 lsr
 ora #$30
 cmp mu_sh+12
 beq @e
 sta mu_sh+12
 ldx fxp
 bne @e
 sta $400C
@e: plp
 beq @r
 lda mu_sh+14
 ldx fxp
 bne @r
 sta $400E
@r: rts
@q: lda #$30
 cmp mu_sh+12
 beq @r
 sta mu_sh+12
 ldx fxp
 bne @r
 sta $400C
 rts
; ---------------------------------------------------------------- shared by the voices, X = 0, 2, 4
mu_stp: dec mu_Acn,x
 bne @r
 lda mu_sA,x
 sta mu_t
 lda mu_sA+1,x
 sta mu_t+1
 ldy mu_Aix,x
@n: lda (mu_t),y
 iny
 cmp #$80
 bcc @ev
 cmp #$c0
 bcs @at
 cmp #$a0
 and #31
 bcs @in
 sta mu_Adu,x
 bcc @n
@in: sta mu_Ani,x
 bcs @n
@at: and #15
 sta mu_Ana,x
 bcs @n
@rest: cpx #4
 beq @tr
 lda mu_Aow,x
 bne @fin
 lda mu_Ano,x
 bmi @fin
 lda mu_Aof,x
 bpl @fin
 inc mu_Aof,x        ; key up
 bpl @fin
@tr: lda #$ff
 sta mu_Ano,x
@fin: tya
 sta mu_Aix,x
@r: rts
@ev: sta mu_v
 lda mu_Adu,x
 sta mu_Acn,x
 lda mu_v
 cmp #$7c
 bcc @note
 beq @bend
 cmp #$7e
 beq @fin
 bcs @rest
 lda #2             ; slide: the attack is skipped
 bne @b2
@bend: lda #0
@b2: sta mu_v
 lda (mu_t),y
 iny
 sty mu_c
 tay
 lda MU_BL,y
 sta mu_bA,x
 lda MU_BH,y
 sta mu_bA+1,x
 ldy mu_c
 lda (mu_t),y
 iny
 sta mu_Ano,x
 lda #0
 sta mu_Abi,x
 lda #1
 bne @go
@note: sta mu_Ano,x
 lda #0
 sta mu_v
@go: sta mu_Abo,x
 tya
 sta mu_Aix,x
 cpx #4
 beq @r
 lda mu_Ani,x
 cmp mu_Ain,x
 beq @si
 sta mu_Ain,x
 tay
 lda MU_IE,y
 sta mu_eA,x
 lda MU_IF,y
 sta mu_eA+1,x
.py
for t,f in(('IN','el'),('IL','eo'),('PS','ps'),('PE','pe'),('PL','pl'),('DT','dt'),('VB','vb'),('OW','ow')): emit(f' lda MU_{t},y\n sta mu_A{f},x')
.endpy
@si: lda mu_Ana,x
 sta mu_Aat,x
 lda #$ff
 sta mu_Aof,x
 lda mu_v
 sta mu_Aei,x
 sta mu_At,x
 clc
 adc mu_Aps,x
 cmp mu_Ape,x
 bcc *+5
 lda mu_Apl,x
 sta mu_Api,x
 rts
mu_bend: lda mu_bA,x ; next value of the bend list -> A
 sta mu_t
 lda mu_bA+1,x
 sta mu_t+1
 ldy mu_Abi,x
@rb: lda (mu_t),y
 cmp #$7e
 bcc @bi
 cmp #$80
 bcs @bi
 cmp #$7f
 beq @be
 iny                 ; loop inside the list
 lda (mu_t),y
 tay
 bcc @rb
@be: lda #0
 sta mu_Abo,x
 rts
@bi: pha
 iny
 tya
 sta mu_Abi,x
 pla
 rts
mu_voc: sta mu_c       ; A = envelope byte -> mu_c volume+duty, mu_t period
 ldy mu_Aof,x
 bmi @s
 and #$f0            ; key is up: the note's own quiet echo
 ora MU_OF,y
 sta mu_c
 cpy #10
 bcs @s
 inc mu_Aof,x
@s: lda mu_Aat,x
 beq @p
 lda mu_c
 and #15
 sec
 sbc mu_Aat,x
 bcs *+4
 lda #0
 sta mu_t
 lda mu_c
 and #$f0
 ora mu_t
 sta mu_c
@p: lda mu_Abo,x
 beq *+5
 jsr mu_bend
 clc
 adc mu_Adt,x
 sta mu_d
 ldy mu_Api,x
 lda MU_PT,y
 clc
 adc mu_Ano,x
 sta mu_n
 lda mu_At,x
 cmp #17
 bcc @nv
 ldy mu_Avb,x
 iny
 beq @nv
 lsr
 and #7
 tay
 lda MU_VP,y
 beq @nv
 sta mu_v
 ldy mu_Avb,x
 lda MU_VL,y
 sta mu_t
 lda MU_VH,y
 sta mu_t+1
 ldy mu_n
 lda (mu_t),y
 lsr mu_v
 bcs *+6
 lsr
 lsr
 lsr
 lsr
 and #15
 bit mu_v
 bvc @vp
 eor #$ff
 sec
 bcs @va
@vp: clc
@va: adc mu_d
 sta mu_d
@nv: lda mu_Aof,x
 bpl @fr
 inc mu_At,x
 lda mu_At,x
 cmp #33
 bcc *+7
 lda #17
 sta mu_At,x
 inc mu_Aei,x
 lda mu_Aei,x
 cmp mu_Ael,x
 bcc @e
 lda mu_Aeo,x
 sta mu_Aei,x
@e: inc mu_Api,x
 lda mu_Api,x
 cmp mu_Ape,x
 bcc @fr
 lda mu_Apl,x
 sta mu_Api,x
@fr: ldy mu_n
 lda mu_d
mu_per: sta mu_t       ; A = signed offset, Y = note -> mu_t, A = low, high of the period
 lda #0
 bit mu_t
 bpl *+4
 lda #$ff
 sta mu_v
 clc
 lda mu_t
 adc MU_FL,y
 sta mu_t
 lda mu_v
 adc MU_FH,y
 sta mu_t+1
 rts
mu_adv: clc
 adc mu_oP
 sta mu_oP
 bcc *+4
 inc mu_oP+1
 lda #1
 rts
MU_OF: .byte 4,4,3,3,2,2,2,1,1,1,0
MU_VP: .byte 0,1,2,1,0,$81,$82,$81
mu_codeend:
