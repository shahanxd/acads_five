# Microprocessor: last-hour revision

Only what scores. You pick **2 of 3 parts** in every question, so lock in the **★** items first. Every ★ came 3 to 4 times in the 2022–2025 papers.

---

## Q1: Architecture (CO1)

**★ 8085 vs 8086** (asked 4 times)

| | 8085 | 8086 |
| --- | --- | --- |
| Data bus | 8-bit | 16-bit |
| Address bus | 16 lines → **64 KB** | 20 lines → **1 MB** |
| Memory | Linear | **Segmented** (CS DS SS ES) |
| Pipelining | No | **Yes** (BIU + EU, **6-byte queue**) |
| Flags | 5 | 9 |
| MUL/DIV, strings | No | Yes |
| I/O ports | 256 | 65,536 |
| Interrupts | 5 + RST 0–7 | 256 types (IVT) |
| Modes | One | Min / Max (MN/MX̅ pin) |

**★ 8085 pins:** 40 pins, +5 V, clock = crystal ÷ 2. The 7 groups:

- **Power/clock:** Vcc, Vss, X1, X2, CLK OUT.
- **Address:** A15–A8.
- **Multiplexed:** AD7–AD0 (low address first, then data).
- **Control:** **ALE**, RD̅, WR̅, IO/M̅, S1, S0, READY.
- **Interrupts:** TRAP, RST 7.5, RST 6.5, RST 5.5, INTR, INTA̅.
- **DMA:** HOLD, HLDA.
- **Reset/serial:** RESET IN̅, RESET OUT, SID, SOD.

**ALE + a 74LS373 latch** split the address from the data on AD7–AD0.

**Status codes (IO/M̅ S1 S0):** say "**fetch 011, read 010, write 001**". I/O is the same with IO/M̅ = 1:

| Cycle | IO/M̅ S1 S0 |
| --- | --- |
| Opcode fetch | 011 |
| Memory read | 010 |
| Memory write | 001 |
| I/O read | 110 |
| I/O write | 101 |

**★ Timing diagram method** (SHLD, OUT, IN and LDA have all been asked):

- **Machine cycles:** opcode fetch = **4T**; every other cycle = **3T**.
- **One cycle per byte** of the instruction, **plus one per data byte** read or written.
- **In every cycle:** ALE high in T1, the low address in T1, data in T2–T3, RD̅ or WR̅ low in T2–T3.

| Instruction | Cycles | T |
| --- | --- | --- |
| LDA addr | Fetch, Read, Read, **Mem Read** | 13 |
| STA addr | Fetch, Read, Read, **Mem Write** | 13 |
| SHLD addr | Fetch, Read, Read, **Write L**, **Write H** | 16 |
| OUT port | Fetch, Read, **I/O Write** (port on both address halves, e.g. 2626H) | 10 |
| IN port | Fetch, Read, **I/O Read** | 10 |

**8085 blocks:**

- **ALU group:** ALU, Accumulator, Temp register, Flags.
- **Registers:** B C D E H L, W Z, **PC**, **SP**.
- **IR → Decoder → Timing and control.**
- **Interrupt control**, **serial I/O control**.
- **Address buffer** and **address/data buffer**.

**8086 blocks:**

- **BIU:** CS DS SS ES, IP, address adder, 6-byte queue.
- **EU:** AX BX CX DX, SP BP SI DI, ALU, flags, control unit.
- **Physical address = segment × 10H + offset.** Example: 4321H:1000H → **44210H**.

---

## Q2: Flags and instructions (CO2)

**★ The 3 tiny programs** (came word for word in 2022, 2024 and 2025):

| Program | Answer |
| --- | --- |
| ORA A, JM NEXT, CMA, ADI 01H | Outputs the **absolute value** (two's complement if negative) |
| 9FH + 82H, JC Display, XRA A | 9F + 82 = 121H → **CY = 1** → **PORT1 = 00H** |
| SUI 60H, JC …, SUI 90H, JC … | **PORT2 shows 60H to 8FH**; everything else sends 00H to PORT1 |

**★ 8085 flags** (bits D7 to D0): **S Z x AC x P x CY**.

| Flag | Set when | Jumps |
| --- | --- | --- |
| S | bit 7 = 1 | JM / JP |
| Z | result = 0 | JZ / JNZ |
| AC | carry from bit 3 to bit 4 | (DAA only) |
| P | **even** number of 1s | JPE / JPO |
| CY | carry, or borrow | JC / JNC |

**Example:** 9BH + 75H = 110H → S 0, Z 0, AC 1, P 0, CY 1.

**Which instructions touch flags:**

- MOV, MVI, LDA, INX, DCX: no flags.
- INR, DCR: all flags except CY.
- DAD, rotates: CY only.

**8086 flags:** the same five plus **OF** (signed overflow), and three control flags: **TF** (single step), **IF** (interrupts), **DF** (string direction).

**★ Instruction meanings:** write the syntax, one line of meaning, and a 2-line example. Only DAD changes a flag (CY).

| Instruction | Meaning |
| --- | --- |
| **STAX B/D** | [BC or DE] ← A |
| **SHLD addr** | [addr] ← L, [addr+1] ← H |
| **LHLD addr** | L ← [addr], H ← [addr+1] |
| **DAD rp** | HL ← HL + rp (CY only) |
| **XCHG** | swap HL ↔ DE (on the 8086, any two operands) |
| **XTHL** | swap HL ↔ top of the stack |
| **SPHL** | SP ← HL |
| **LOOP label** | CX − 1; jump if CX ≠ 0 |
| **MOVSB / MOVSW** | [DS:SI] → [ES:DI]; SI and DI ± 1 (or ± 2); DF decides up or down; use with REP |

---

## Q3: 8085 programs (CO3)

**★ Sorting more than 255 numbers** (asked every year). Both counters are **16-bit**, and you test for zero with **`MOV A,D` + `ORA E`**.

N − 1 for each size: 300 → **012BH**, 350 → **015DH**, 400 → **018FH**.

```
        LXI H, 012BH    ; passes = N-1
        SHLD 2100H      ; save pass counter
OUTER:  LXI H, 2200H    ; start of array
        LXI D, 012BH    ; comparisons = N-1
INNER:  MOV A, M
        INX H
        CMP M           ; current vs next
        JNC SKIP        ; DESCENDING. (ascending: JC SKIP + JZ SKIP)
        MOV B, M        ; swap
        MOV M, A
        DCX H
        MOV M, B
        INX H
SKIP:   DCX D
        MOV A, D
        ORA E
        JNZ INNER
        LHLD 2100H
        DCX H
        SHLD 2100H
        MOV A, H
        ORA L
        JNZ OUTER
        HLT
```

**★ Mod-N counter with a delay** (asked every year), clock period 0.5 µs.

**The delay loop:**

```
DELAY:  LXI B, COUNT
DLOOP:  DCX B           ; 6T
        MOV A, C        ; 4T
        ORA B           ; 4T
        JNZ DLOOP       ; 10T   -> 24T per loop
        RET
```

**The calculation:** T = delay ÷ 0.5 µs, then COUNT = T ÷ 24.

- 50 ms → 100,000 T → **1047H**
- 60 ms → 120,000 T → **1388H**
- 90 ms → 180,000 T → **1D4CH**

**The counter:**

```
        LXI SP, 27FFH
START:  MVI D, 00H      ; count in D (DELAY destroys A)
NEXT:   MOV A, D
        OUT 01H         ; display
        CALL DELAY
        INR D
        MOV A, D
        CPI 0AH         ; mod-10 (mod-9: CPI 09H)
        JNZ NEXT
        JMP START
```

**★ 8×8 multiplication** (repeated addition):

```
        LDA 2500H
        MOV E, A
        MVI D, 00H      ; DE = multiplicand
        LDA 2501H
        MOV C, A        ; C = multiplier
        LXI H, 0000H    ; product = 0
        CPI 00H
        JZ STORE
LOOP:   DAD D           ; HL += multiplicand
        DCR C
        JNZ LOOP
STORE:  SHLD 2502H
        HLT
```

**Backups** (the idea only; one line each):

- **HCF:** subtract the smaller from the larger until they are equal (`CMP B`, `JZ DONE`, `JC LESS`, `SUB B`).
- **Factorial:** HL = 1; multiply HL by n, n−1, … 2, each step as repeated DAD. Fits up to 8! = 9D80H.
- **16 ÷ 8 division:** subtract the divisor (SUB E / SBB D) until there is a borrow; count in BC; add the divisor back to get the remainder.
- **Binary → decimal:** subtract 100 (64H) while you can → hundreds; subtract 10 (0AH) while you can → tens; what's left is the units.

---

## Q4: Interfacing (CO4)

**★ Memory-mapped vs I/O-mapped** (one table answers both questions):

| | Memory-mapped | I/O-mapped |
| --- | --- | --- |
| Address | 16-bit, part of memory | 8-bit, **256 ports** |
| Instructions | Any memory instruction (STA, LDA, MOV M) | **Only IN / OUT** |
| IO/M̅ | 0 → MEMR̅, MEMW̅ | 1 → IOR̅, IOW̅ |
| Decoding | 16 lines, more hardware | 8 lines, simple |
| Drawback | Uses up memory space | Limited instructions; data only through A |

**What to draw:**

- An **address decoder** (a NAND gate with inverters).
- Its output combined with **IOW̅** → enables a **latch (74LS373)** that drives the LEDs (output port).
- Its output combined with **IOR̅** → enables a **buffer (74LS244)** that reads the switches (input port).

**★ 8255 PPI:**

- **Ports A, B, C:** 8 bits each; C splits into upper and lower halves.
- **A1 A0** select the register: 00 = A, 01 = B, 10 = C, 11 = control.
- **Modes:** 0 = simple I/O, 1 = handshake, 2 = bidirectional (port A only), BSR = set or reset single bits of port C.
- **Control word:** D7 = 1 for I/O mode; then group A mode, A, C-upper, group B mode, B, C-lower (1 = input).
- **80H** = all ports output. **90H** = A input, B and C output.

**Example program:** `MVI A,90H` / `OUT 83H` / `IN 80H` / `OUT 81H`. It reads the switches on port A and shows them on the LEDs on port B.

**★ Interrupts, RIM and SIM:**

| Interrupt | Priority | Maskable | Vector |
| --- | --- | --- | --- |
| TRAP | 1 | **No** | 0024H |
| RST 7.5 | 2 | Yes (edge-triggered) | 003CH |
| RST 6.5 | 3 | Yes | 0034H |
| RST 5.5 | 4 | Yes | 002CH |
| INTR | 5 | Yes, **non-vectored** | — |

- **Software interrupts:** RST n → address n × 8.
- **EI / DI** enable or disable everything except TRAP.

**SIM bits:**

| D7 | D6 | D4 | D3 | D2–D0 |
| --- | --- | --- | --- | --- |
| SOD | SDE | R7.5 | **MSE** | M7.5, M6.5, M5.5 (1 = masked) |

**RIM bits:**

| D7 | D6–D4 | D3 | D2–D0 |
| --- | --- | --- | --- |
| SID | **pending** 7.5, 6.5, 5.5 | **IE** | the masks |

**Examples:**

- `MVI A,08H` + `SIM` + `EI` → all three RSTs enabled.
- `MVI A,0DH` + `SIM` → masks 7.5 and 5.5.

**Multiple devices on INTR:** a 74LS148 priority encoder plus a buffer put **RST n (11 XXX 111)** on the data bus during INTA̅. Or use an **8259**.

**8257 DMA** (sequence: DRQ → HRQ → HOLD → HLDA → DACK̅ → transfer → TC):

- 4 channels.
- 14-bit count = number of bytes − 1. Top 2 bits: 01 = write (I/O → memory), 10 = read (memory → I/O).
- Example: mode word 41H, count 43FFH for 1024 bytes into memory.

---

## Q5: 8086 (CO5)

**★ Count positive and negative** (asked 4 times). **Even/odd** is the same program with `TEST AX,1` / `JZ EVEN` in place of the test.

```
DATA SEGMENT
    LIST DW 5, -3, 0, 100, -1
    N    EQU 5
    POS  DW ?
    NEGC DW ?
DATA ENDS
CODE SEGMENT
    ASSUME CS:CODE, DS:DATA
START:    MOV AX, DATA
          MOV DS, AX
          LEA SI, LIST
          MOV CX, N
          XOR BX, BX          ; positive count
          XOR DX, DX          ; negative count
NEXT:     MOV AX, [SI]
          CMP AX, 0
          JL NEGATIVE         ; (even/odd: TEST AX,1 / JZ EVEN)
          JZ CONT
          INC BX
          JMP CONT
NEGATIVE: INC DX
CONT:     ADD SI, 2
          LOOP NEXT
          MOV POS, BX
          MOV NEGC, DX
          MOV AH, 4CH
          INT 21H
CODE ENDS
END START
```

**★ Assembly with C:** the answer is **yes**, in two ways.

- **Inline:** `asm { mov ax, a  add ax, b  mov sum, ax }` inside a C function.
- **Separate .ASM module:** declare the procedure `PUBLIC _add2`, assemble it with MASM/TASM, write `extern int add2(int,int);` in C, and link the two. Arguments come on the stack ([BP+4], [BP+6]); the result goes back in **AX**.

**★ Software interrupts:** `INT n` jumps through the **IVT** at **n × 4** (256 types); `IRET` returns.

| Call | Service |
| --- | --- |
| INT 21H, AH = 09H | Print the string at DS:DX (ends in `$`) |
| INT 21H, AH = 01H | Read a key |
| INT 21H, AH = 02H | Print a character |
| INT 21H, AH = 4CH | Exit |
| INT 10H | BIOS video |
| INT 16H | BIOS keyboard |

**★ Addressing modes** (assume DS = 2000H, BX = 0100H, SI = 0050H):

| Mode | Example | Address |
| --- | --- | --- |
| Immediate | MOV AX, 1234H | — |
| Register | MOV AX, BX | — |
| Direct | MOV AX, [5000H] | 25000H |
| Register indirect | MOV AX, [BX] | 20100H |
| Based | MOV AX, [BX+08] | 20108H (BP uses SS) |
| Indexed | MOV AX, [SI+08] | 20058H |
| Based indexed | MOV AX, [BX+SI] | 20150H |
| Based indexed + displacement | MOV AX, [BX+SI+08] | 20158H |
| String | MOVSB | DS:SI → ES:DI |
| I/O | IN AL, 80H / IN AL, DX | port space |
| Implied | CLC, STD | — |

**Binary → BCD (8086):** `DIV BX` with BX = 10, five times (clear DX each time). The remainders are the digits, units first. Pack two per byte with `SHL AL,4` and `OR`. Example: FFFFH → 06 55 35.

---

## Writing for full marks

- **Programs:** a memory map → the algorithm in 3–4 steps → code with a **comment on every line** → one sample run.
- **Theory:** a diagram → a table → a one-line conclusion in **bold**.
- **Delay questions:** show the T-state arithmetic line by line. Most of the marks are in the calculation.
