# Microprocessor Crash Doc: the last 7 hours

This is everything that realistically comes in the endsem, in one place. I went through every endsem paper we have (2022, 2023, 2024, 2025, and the 2022 minor). **The paper barely changes.** Some questions show up word for word every year, and the rest come from a small pool.

**The format (2024 and 2025):** 5 questions × 9 marks = 45. Each question has 3 parts of 4.5 marks, and you **attempt any 2**. So per question you only need 2 of the topics below solid. Each section marks the **must** topics, the ones that came most often. If you know those cold, you can pick your 2 every time.

Every program here was run on an 8085 simulator or an x86 emulator, so you can copy it as it is.

---

## The 7-hour plan

| Hour | Do | Why |
| --- | --- | --- |
| 1 | **Q2**: flags, the 3 tiny programs, the instruction meanings | Easiest 9 marks; the 3 tiny programs came **every single year** |
| 2 | **Q1**: 8085 block diagram, 8085 pins, timing diagrams, 8085 vs 8086 | Pure drawing + memory |
| 3–4 | **Q3**: multiplication, sorting (N > 255), mod-N counter with delay; skim HCF, factorial, division, binary→decimal | Write each must-program **once by hand**. Reading isn't enough |
| 5 | **Q4**: I/O-mapped vs memory-mapped, interrupts + RIM/SIM, 8255, 8257 | Theory with one diagram each |
| 6 | **Q5**: positive/negative count, even/odd count, assembly with C + INT 21H, addressing modes | One skeleton, then small changes |
| 7 | From memory on blank paper: the 3 tiny programs, the delay calculation, the sort, one 8086 program, the 8085 vs 8086 table. Check against this doc | This is what makes it stick |

**Exam tips:**
- Write comments on **every** program line. Every question says "well documented".
- Write the memory map and the algorithm first. Add a sample run at the end.
- For every theory answer: a diagram, a table, and a one-line conclusion.

---

## Q1: Architecture, pins, timing (CO1)

**Asked so far:**

| Topic | Years |
| --- | --- |
| 8085 block diagram | 2022, 2024 |
| 8085 pins | 2022, 2023, 2025 |
| 8086 block diagram | 2023, 2025 |
| 8085 vs 8086 | 2022, 2023, 2024, minor |
| Timing diagram | SHLD 2022, OUT 2023, IN 2024, LDA 2025 |

**Must:** the timing diagram, 8085 pins, and 8085 vs 8086 (all easy to score). Know the two block diagrams as backup.

### 1.1 8085 functional block diagram

<img alt="8085 functional block diagram" src="images/microprocessor-8085-short-01.png" style="width:62%">

All the blocks talk over one **8-bit internal data bus**. Explain it in five groups:

1. **ALU group:**
   - **ALU:** add, subtract, AND, OR, compare, rotate.
   - **Accumulator A:** always one input, and the result goes back into it.
   - **Temporary register:** holds the second input.
   - **Flag register:** S, Z, AC, P, CY.
2. **Register array:**
   - **B, C, D, E, H, L:** 8-bit registers that pair up as BC, DE, HL. HL is the memory pointer, written **M**.
   - **W, Z:** hidden registers used inside an instruction.
   - **PC (16-bit):** address of the next byte.
   - **SP (16-bit):** top of the stack.
   - **Incrementer/decrementer address latch.**
3. **Instruction register → decoder → timing and control:** generates **ALE, RD̅, WR̅, IO/M̅, S1, S0** in step with the clock. It also handles READY, RESET and HOLD/HLDA.
4. **Interrupt control:** INTR, INTA̅, RST 5.5, RST 6.5, RST 7.5, TRAP.
5. **Serial I/O control:** SID, SOD.
6. **Address buffer** (A15–A8) and **address/data buffer** (AD7–AD0).

*Example to write:* on `ADD B`, the opcode goes into the IR and is decoded. B goes into the temp register, the ALU adds it to A, the result goes to A, and the flags update.

### 1.2 8085 pin diagram

<img alt="8085 pin diagram" src="images/microprocessor-8085-short-03.png" style="width:42%">

The 8085 is a 40-pin chip on a single +5 V supply.

| Group | Pins | Function |
| --- | --- | --- |
| Power, clock | Vcc 40, Vss 20, X1 X2 (1, 2), CLK OUT 37 | The chip runs at **half** the crystal frequency |
| Address | A15–A8 (21–28) | High address byte |
| Multiplexed | AD7–AD0 (12–19) | Low address byte first (in T1), then data |
| Control/status | ALE 30, RD̅ 32, WR̅ 31, IO/M̅ 34, S1 33, S0 29, READY 35 | Type of bus cycle; READY low → wait states |
| Interrupts | TRAP 6, RST 7.5 7, RST 6.5 8, RST 5.5 9, INTR 10, INTA̅ 11 | Requests from devices |
| DMA | HOLD 39, HLDA 38 | Bus request and grant |
| Reset, serial | RESET IN̅ 36, RESET OUT 3, SID 5, SOD 4 | Reset makes PC = 0000H |

**Status table** (learn it; it is also used in every timing diagram):

| Cycle | IO/M̅ | S1 | S0 |
| --- | --- | --- | --- |
| Opcode fetch | 0 | 1 | 1 |
| Memory read | 0 | 1 | 0 |
| Memory write | 0 | 0 | 1 |
| I/O read | 1 | 1 | 0 |
| I/O write | 1 | 0 | 1 |

**ALE** is high in T1 of every cycle. A **74LS373 latch** catches A7–A0 from AD7–AD0 while ALE is high. That is called *demultiplexing*.

### 1.3 Timing diagrams: one method for every instruction

**The method:**
- One machine cycle per byte fetched, plus one per data byte read or written.
- Opcode fetch = **4T**. Every other cycle = **3T**.
- In each cycle: **ALE** is high in T1, the low address is on AD7–AD0 in T1, and the data is on AD7–AD0 in T2–T3. **RD̅** (read) or **WR̅** (write) is low in T2–T3.

Draw it in this shape (this is LDA 2150H at 2000H, asked in 2025):

<img alt="Timing diagram of LDA 2150H" src="images/mp-timing-lda.svg" style="width:92%">

The ones asked so far. Copy the right row into the diagram:

| Instruction | Bytes in memory | Machine cycles | T |
| --- | --- | --- | --- |
| **LDA 2150H** at 2000H | 2000: 3A, 2001: 50, 2002: 21 | Fetch (2000) → Read (2001 → 50) → Read (2002 → 21) → **Mem read (2150 → data into A)** | 4+3+3+3 = **13** |
| **OUT 26H** at 2400H | 2400: D3, 2401: 26 | Fetch (2400) → Read (2401 → 26) → **I/O write**: address **2626H** (port on both A15–A8 and A7–A0), data = A, IO/M̅ = 1, S1 S0 = 01, WR̅ low | 4+3+3 = **10** |
| **IN 68H** at 2300H | 2300: DB, 2301: 68 | Fetch (2300) → Read (2301 → 68) → **I/O read**: address **6868H**, data → A, IO/M̅ = 1, S1 S0 = 10, RD̅ low | 4+3+3 = **10** |
| **SHLD 2060H** at 2500H | 2500: 22, 2501: 60, 2502: 20 | Fetch (2500) → Read (2501 → 60) → Read (2502 → 20) → **Mem write (2060 ← L)** → **Mem write (2061 ← H)**; S1 S0 = 01, WR̅ low | 4+3+3+3+3 = **16** |
| STA 2050H | 32, 50, 20 | Fetch → Read → Read → Mem write (2050 ← A) | 13 |

**What to write under the diagram:**
- **A15–A8** shows the high byte of each address. In the I/O cycle it repeats the port number.
- **IO/M̅** is 0 for the memory cycles and 1 for the I/O cycle.
- Time at 3 MHz: T = 0.33 µs, so 10T = 3.3 µs and 13T = 4.33 µs.

### 1.4 8086 block diagram (BIU + EU)

<img alt="8086 architecture" src="images/microprocessor-8086-theory-short-01.png" style="width:62%">

- **BIU (Bus Interface Unit):** does all memory and I/O transfers.
  - Segment registers **CS, DS, SS, ES**.
  - **IP:** the 8086's program counter.
  - **Address adder:** physical address = segment × 10H + offset. Example: CS = 4321H, IP = 1000H → **44210H**.
  - **6-byte instruction queue:** prefetches instruction bytes.
- **EU (Execution Unit):** decodes and executes.
  - **AX, BX, CX, DX:** each splits into high and low bytes (AH/AL …). AX is the accumulator, BX the base, CX the count, DX the data/port register.
  - **SP, BP, SI, DI:** stack and index pointers.
  - **16-bit ALU**, a **flag register with 9 flags**, and the **control unit**.
- **Pipelining:** the BIU fetches the next bytes **while** the EU executes the current instruction. A jump **flushes** the queue.
- **Segmentation:** 1 MB of memory, used in 64 KB segments. Programs can be relocated, and code, data and stack stay apart.
- **Two memory banks:** even bank (A0) and odd bank (BHE̅).
- **MN/MX̅ pin:** minimum mode (1, single CPU) or maximum mode (0, with an 8087 and an 8288 bus controller).

### 1.5 8085 vs 8086 (asked 4 times)

| Basis | 8085 | 8086 |
| --- | --- | --- |
| Data bus / word | 8-bit | 16-bit |
| Address bus | 16 lines → 64 KB | 20 lines → 1 MB |
| Memory | Linear | Segmented (CS, DS, SS, ES) |
| Pipelining | None | BIU + EU with a 6-byte queue |
| Registers | A, B–L, SP, PC | AX–DX, SP, BP, SI, DI, 4 segment registers, IP |
| Flags | 5 | 9 (adds OF, TF, IF, DF) |
| Multiply/divide | No | MUL, IMUL, DIV, IDIV |
| String instructions | No | MOVSB, CMPSB, … with REP |
| I/O ports | 256 | 65,536 |
| Interrupts | 5 hardware + RST 0–7 | 256 types via the IVT |
| Modes | One | Minimum / maximum |
| Clock | 3 MHz | 5–10 MHz |
| Pins multiplexed | AD7–AD0 | AD15–AD0, plus A19–A16/S6–S3 |

---

## Q2: Flags, reading programs, instructions (CO2)

**Asked so far:**

| Topic | Years |
| --- | --- |
| Flags | 8085 in 2023 and 2025; 8086 in 2024 |
| The **same 3 tiny programs** | 2022, 2024, 2025 |
| Instruction meanings | STAX/SHLD/LOOP/MOVSB, LHLD/DAD/LOOP/MOVSB, SHLD/XCHG/LOOP/MOVSW, XTHL/SPHL/LOOP/MOVSB |

**Must:** all three. These are the safest marks in the paper.

### 2.1 Flags

<img alt="8085 flags" src="images/microprocessor-8085-short-02.png" style="width:45%">

8085 flag register: `S Z x AC x P x CY` (bits D7 to D0).

| Flag | Set (1) when | Used by |
| --- | --- | --- |
| **S** sign | D7 of the result = 1 (negative) | JM, JP |
| **Z** zero | result = 00H | JZ, JNZ |
| **AC** aux carry | carry from D3 to D4 | DAA only |
| **P** parity | **even** number of 1s | JPE, JPO |
| **CY** carry | carry out of D7, or a **borrow** in subtraction | JC, JNC |

**Example:** `MVI A, 9BH`, `MVI B, 75H`, `ADD B` → 9B + 75 = 110H, so A = 10H.
- S = 0
- Z = 0
- AC = 1 (B + 5 carries out of the low nibble)
- P = 0 (one 1)
- CY = 1

**Setting and resetting flags:**
- Arithmetic and logic instructions affect all flags.
- **MOV, MVI, LDA, LXI** (data transfer) affect **none**.
- **INR/DCR** affect all **except CY**.
- **INX/DCX** affect **none**.
- **DAD** and the rotates affect **only CY**.
- `STC` sets CY. `CMC` complements it.
- `ANA` → CY = 0, AC = 1. `ORA`/`XRA` → CY = 0, AC = 0.
- **CMP B:** A < B → CY = 1; A = B → Z = 1.

**8086** has 9 flags:
- The same five (**CF, PF, AF, ZF, SF**), plus **OF** (overflow, signed: 7FH + 01H = 80H gives OF = 1).
- **Control flags** set by the programmer:
  - **TF:** single-step (trap).
  - **IF:** interrupts on/off, with STI/CLI.
  - **DF:** string direction, with CLD/STD.

<img alt="8086 flags" src="images/microprocessor-8086-theory-short-02.png" style="width:55%">

### 2.2 The three tiny programs (memorise the answers)

**(i)** `MVI A,Byte; ORA A; JM NEXT; OUT 68H; HLT; NEXT: CMA; ADI 01H; OUT 68H; HLT`
- `ORA A` sets S from bit 7.
- A positive byte goes out as it is.
- A negative byte is two's-complemented (CMA + 1), which makes it positive.
- Example: FBH (−5) → 05H.

**It outputs the absolute value (magnitude) of the signed byte.**

**(ii)** `MVI A,9FH; ADI 82H; JC Display; OUT PORT1; HLT; Display: XRA A; OUT PORT1; HLT`
- 9FH + 82H = 121H, so A = 21H and **CY = 1**.
- JC jumps to Display, where `XRA A` clears A.

**PORT1 = 00H.**

**(iii)** `MVI A,BYTE1; MOV B,A; SUI 60H; JC NEXT1; MOV A,B; SUI 90H; JC NEXT2; NEXT1: XRA A; OUT PORT1; HLT; NEXT2: MOV A,B; OUT PORT2; HLT`
- Byte < 60H → borrow → 00H to PORT1.
- 60H ≤ byte < 90H → second SUI borrows → the byte goes to PORT2.
- Byte ≥ 90H → no borrow either time → 00H to PORT1.

**PORT2 shows 60H to 8FH (96 to 143).**

(In 2022 the labels were DELETE/DISPLAY instead of NEXT1/NEXT2. Same answer.)

### 2.3 Instruction meanings: syntax, meaning, example

| Instruction | Syntax | Meaning | Example |
| --- | --- | --- | --- |
| **STAX** | `STAX B` / `STAX D` | [BC] or [DE] ← A | `LXI B,2500H; MVI A,32H; STAX B` → [2500H] = 32H |
| **SHLD** | `SHLD addr` | [addr] ← L, [addr+1] ← H | HL = 1234H; `SHLD 2060H` → [2060] = 34, [2061] = 12 |
| **LHLD** | `LHLD addr` | L ← [addr], H ← [addr+1] | [2050] = 0A, [2051] = 20 → `LHLD 2050H` → HL = 200AH |
| **DAD** | `DAD rp` | HL ← HL + rp; **only CY** changes | HL = 1234H, BC = 1111H; `DAD B` → HL = 2345H |
| **XCHG** | `XCHG` (8085); `XCHG op1, op2` (8086) | 8085: swap HL ↔ DE. 8086: swap any two operands | HL = 1111, DE = 2222 → swapped. 8086: `XCHG AX, BX` |
| **XTHL** | `XTHL` | L ↔ [SP], H ↔ [SP+1]; SP unchanged | Swap HL with the top of the stack |
| **SPHL** | `SPHL` | SP ← HL | `LXI H,3000H; SPHL` → the stack starts at 3000H |
| **LOOP** | `LOOP label` (8086) | CX ← CX − 1; jump if CX ≠ 0 | `MOV CX,5` … `LOOP AGAIN` repeats 5 times |
| **MOVSB** | `MOVSB` / `REP MOVSB` (8086) | byte [DS:SI] → [ES:DI]; SI, DI ± 1 (DF = 0: +, DF = 1: −) | `CLD; MOV SI,100H; MOV DI,200H; MOV CX,5; REP MOVSB` copies 5 bytes |
| **MOVSW** | `MOVSW` | Same, but a word; SI, DI ± 2 | `REP MOVSW` with CX = number of words |

*Write each one as: syntax line, one-line meaning, flags affected (none for all except DAD), a 2-line example.*

---

## Q3: 8085 programs (CO3)

**Asked so far:**

| Program | Years |
| --- | --- |
| 8×8 multiplication | 2022, 2025 |
| 16×8 division | 2022 |
| HCF | 2024 |
| Binary → decimal | 2023 |
| Factorial | 2023 |
| **Sort N > 255 numbers** | 400 asc 2022 and 2024, 350 desc 2023, 300 desc 2025 |
| **Mod-N counter with delay** | mod-10 90 ms 2022, mod-9 60 ms 2023 and 2024, mod-10 50 ms 2025 |

**Must:** the **sort** and the **counter** (asked 4 years in a row each) and **multiplication**. Then HCF, factorial and division as backup.

### 3.1 8×8 multiplication (without shifting): repeated addition

Multiplicand at 2500H, multiplier at 2501H → product at 2502H (low) and 2503H (high).

```
        LDA 2500H       ; A = multiplicand
        MOV E, A
        MVI D, 00H      ; DE = 00:multiplicand (16-bit)
        LDA 2501H       ; A = multiplier
        MOV C, A        ; C = multiplier = number of additions
        LXI H, 0000H    ; HL = product = 0
        CPI 00H         ; multiplier = 0 ?
        JZ STORE        ; yes: product stays 0
LOOP:   DAD D           ; HL = HL + multiplicand
        DCR C           ; one addition done
        JNZ LOOP        ; repeat multiplier times
STORE:  SHLD 2502H      ; [2502H] = low byte, [2503H] = high byte
        HLT
```

Sample runs: 05H × 03H = 000FH, and FFH × FFH = FE01H.

### 3.2 Sorting N > 255 numbers (bubble sort with 16-bit counters)

**The trick:** N > 255 doesn't fit in an 8-bit register, so both counters must be **16-bit**. `DCX` doesn't set flags, so test for zero with `MOV A,D` + `ORA E`.

**Counter = N − 1 in hex:**
- 300 → **012BH**
- 350 → **015DH**
- 400 → **018FH**

This version: 300 numbers from 2200H, **descending** (2025). For the other years, change only the counter and the start address.

```
        LXI H, 012BH    ; N-1 = 299 passes
        SHLD 2100H      ; keep pass counter in memory
OUTER:  LXI H, 2200H    ; HL -> first number
        LXI D, 012BH    ; DE = N-1 comparisons per pass
INNER:  MOV A, M        ; A = current
        INX H           ; HL -> next
        CMP M           ; compare current with next
        JNC SKIP        ; current >= next: order fine (descending)
        MOV B, M        ; swap: B = next
        MOV M, A        ;   next <- current
        DCX H
        MOV M, B        ;   current <- next
        INX H
SKIP:   DCX D           ; one comparison done
        MOV A, D
        ORA E           ; DE = 0 ?
        JNZ INNER
        LHLD 2100H      ; pass counter
        DCX H
        SHLD 2100H
        MOV A, H
        ORA L           ; all passes done ?
        JNZ OUTER
        HLT
```

**For ascending** (2022 and 2024, 400 numbers from 2500H/2300H): replace `JNC SKIP` with two lines, `JC SKIP` and `JZ SKIP`. Then it swaps only when current > next.

*Simulator check:* 300 random bytes came out exactly sorted.

### 3.3 Mod-N counter with delay (0.5 µs clock)

**Delay loop** (the same one every time):

```
DELAY:  LXI B, COUNT    ; 10 T
DLOOP:  DCX B           ; 6 T
        MOV A, C        ; 4 T
        ORA B           ; 4 T
        JNZ DLOOP       ; 10 T (7 T on the last pass)
        RET             ; 10 T
```

**Calculation** (write all of this in the exam):

```latex
\begin{aligned}
\text{T-states} &= \frac{\text{delay}}{0.5\ \mu s}, \qquad
\text{T} = 10 + 24\,N - 3 \;\Rightarrow\; N \approx \frac{\text{T}}{24}
\end{aligned}
```

| Delay | T-states needed | COUNT N | Hex | Check |
| --- | --- | --- | --- | --- |
| 50 ms | 100,000 | 4167 | **1047H** | 100,015 T = 50.0075 ms |
| 60 ms | 120,000 | 5000 | **1388H** | 120,007 T = 60.0035 ms |
| 90 ms | 180,000 | 7500 | **1D4CH** | 180,007 T = 90.0035 ms |

**Counter program** (mod-10; for mod-9 change `CPI 0AH` to `CPI 09H`, which counts 0 to 8):

```
        LXI SP, 27FFH   ; stack for CALL
START:  MVI D, 00H      ; count = 0
NEXT:   MOV A, D
        OUT 01H         ; display count
        CALL DELAY      ; wait
        INR D           ; next count
        MOV A, D
        CPI 0AH         ; reached 10 ?  (09H for mod-9)
        JNZ NEXT
        JMP START       ; wrap to 0
; DELAY routine from above, with LXI B, 1047H (50 ms) / 1388H (60 ms) / 1D4CH (90 ms)
```

The count is kept in **D**, not A, because DELAY destroys A.

### 3.4 Backup programs (all simulator-checked)

**HCF of two numbers** (2024). Numbers at 2500H and 2501H → HCF at 2502H. Subtract the smaller from the larger until they are equal (Euclid).

```
        LDA 2500H       ; A = first number
        MOV B, A        ; B = first number
        LDA 2501H       ; A = second number
AGAIN:  CMP B
        JZ DONE         ; A = B: that is the HCF
        JC LESS         ; A < B
        SUB B           ; A > B: A = A - B
        JMP AGAIN
LESS:   MOV C, A        ; C = A
        MOV A, B
        SUB C
        MOV B, A        ; B = B - A
        MOV A, C        ; restore A
        JMP AGAIN
DONE:   STA 2502H       ; HCF
        HLT
```

Sample runs: HCF(12, 18) = 6, HCF(36, 24) = 12, HCF(17, 5) = 1. Both numbers must be non-zero.

**Factorial** (2023). n at 2500H (0 to 8) → n! at 2501H–2502H. 8! = 40320 = 9D80H fits in 16 bits. Each step multiplies HL by B, using repeated DAD.

```
        LDA 2500H       ; A = n
        MOV B, A        ; B = current multiplier
        LXI H, 0001H    ; result = 1
NEXT:   MOV A, B
        CPI 02H         ; B < 2 ?
        JC DONE         ; yes: finished
        XCHG            ; DE = result so far
        LXI H, 0000H
        MOV C, B        ; add DE, B times
MUL:    DAD D
        DCR C
        JNZ MUL         ; HL = result x B
        DCR B
        JMP NEXT
DONE:   SHLD 2501H      ; low byte at 2501H, high byte at 2502H
        HLT
```

Sample run: 5! = 0078H (120). Checked for every n from 0 to 8.

**16-bit ÷ 8-bit division** (2022). Dividend at 2500H–2501H, divisor at 2502H → quotient at 2503H–2504H, remainder at 2505H. Repeated subtraction.

```
        LHLD 2500H      ; HL = dividend
        LDA 2502H
        MOV E, A
        MVI D, 00H      ; DE = divisor
        LXI B, 0000H    ; BC = quotient
LOOP:   MOV A, L
        SUB E
        MOV L, A
        MOV A, H
        SBB D
        MOV H, A        ; HL = HL - DE
        JC DONE         ; went below 0
        INX B           ; quotient + 1
        JMP LOOP
DONE:   DAD D           ; add back: HL = remainder
        MOV A, L
        STA 2505H       ; remainder
        MOV L, C
        MOV H, B
        SHLD 2503H      ; quotient
        HLT
```

Sample run: 1000 ÷ 7 → quotient 008EH (142), remainder 6.

**8-bit binary → decimal (BCD)** (2023). Byte at 2500H → hundreds at 2501H, packed tens:units at 2502H.

```
        LDA 2500H
        MVI B, 00H      ; hundreds
        MVI C, 00H      ; tens
HUND:   CPI 64H         ; >= 100 ?
        JC TENS
        SUI 64H
        INR B
        JMP HUND
TENS:   CPI 0AH         ; >= 10 ?
        JC UNITS
        SUI 0AH
        INR C
        JMP TENS
UNITS:  MOV D, A        ; units
        MOV A, B
        STA 2501H       ; hundreds
        MOV A, C
        RLC
        RLC
        RLC
        RLC             ; tens to upper nibble
        ORA D           ; + units
        STA 2502H       ; packed tens:units
        HLT
```

Sample run: FFH (255) → [2501H] = 02, [2502H] = 55H.

---

## Q4: Interfacing, interrupts, DMA (CO4)

**Asked so far:**

| Topic | Years |
| --- | --- |
| Memory-mapped I/O | 2022, 2024 |
| I/O-mapped I/O | 2023, 2025 |
| 8255 PPI | 2022, 2024, minor |
| RIM/SIM | 2023, 2024 |
| 8085 interrupts + multiple INTR | 2025 |
| 8257 DMA | 2025 |

**Must:** memory-mapped vs I/O-mapped (one comparison table answers both), 8255, and interrupts with RIM/SIM.

### 4.1 Memory-mapped vs I/O-mapped I/O

**I/O-mapped (isolated) I/O:**
- A separate space of **256 ports (00H–FFH)**, used only through **IN/OUT**.
- The CPU makes **IO/M̅ = 1**.
- The 8-bit port address appears on both A7–A0 and A15–A8.
- Control signals: **IOR̅** = IO/M̅ high AND RD̅ low; **IOW̅** = IO/M̅ high AND WR̅ low.
- **Input port** = a **tri-state buffer** (74LS244) enabled by decoder + IOR̅.
- **Output port** = a **latch** (74LS373) enabled by decoder + IOW̅.

<img alt="I/O-mapped interfacing" src="images/mp-io-mapped.svg" style="width:75%">

*Decoder example:* output port 85H = 1000 0101.
- A7, A2 and A0 go straight into an 8-input NAND. The other address lines go in through inverters.
- The NAND output goes low only for 85H.
- OR it with IOW̅ to enable the latch.
- Program: `MVI A, 0FH` / `OUT 85H` turns on 4 LEDs. `IN 84H` reads switches from a buffer at 84H.

**Memory-mapped I/O:**
- The device gets a **memory address**, for example 8000H. It is accessed with **any memory instruction**: `STA 8000H`, `LDA 8001H`, `MOV M, A`, even `ADD M`.
- The CPU makes **IO/M̅ = 0**.
- Control signals: **MEMR̅** = IO/M̅ low AND RD̅ low; **MEMW̅** = IO/M̅ low AND WR̅ low.
- **All 16 address lines** are decoded. Example for 8000H: A15 = 1 and A14–A0 = 0. In practice A15 alone is used to select I/O, so memory is restricted to 0000H–7FFFH.
- Program: `MVI A, 0FH` / `STA 8000H` sends A to the LEDs. `LXI H, 8001H` / `MOV A, M` reads switches.

| Basis | Memory-mapped | I/O-mapped |
| --- | --- | --- |
| Address | 16-bit, shares the 64 KB memory space | 8-bit, separate 256 ports |
| Instructions | All memory instructions (LDA, STA, MOV M, ADD M …) | Only IN, OUT |
| Data register | Any register | Only A |
| Control signals | MEMR̅, MEMW̅ (IO/M̅ = 0) | IOR̅, IOW̅ (IO/M̅ = 1) |
| Number of devices | Up to 64 K (minus memory) | 256 in + 256 out |
| Decoding | 16 lines, more hardware | 8 lines, simpler |
| Speed | Slower (13T STA) | Faster (10T OUT) |
| Drawback | Uses up memory space | Few, limited instructions |

### 4.2 8255 PPI (Programmable Peripheral Interface)

**What it is:** a 40-pin programmable chip that connects I/O devices to the CPU. It has **three 8-bit ports: A, B and C**. Port C splits into C-upper and C-lower.
- **Pins:** D7–D0 to the data bus, CS̅, RD̅, WR̅, RESET, and **A1 A0**.
- **A1 A0 select the register:** 00 = port A, 01 = port B, 10 = port C, 11 = control register.
- **Group A** = port A + C-upper. **Group B** = port B + C-lower.

**Modes:**
- **Mode 0:** simple I/O.
- **Mode 1:** strobed I/O with handshake (port C gives STB̅, IBF, INTR).
- **Mode 2:** bidirectional port A.
- **BSR mode** (D7 = 0): sets or resets single bits of port C.

**Control word** (I/O mode, D7 = 1):

| D7 | D6 D5 | D4 | D3 | D2 | D1 | D0 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Group A mode | Port A (1 = in) | C upper (1 = in) | Group B mode | Port B (1 = in) | C lower (1 = in) |

**Example:** switches on port A, LEDs on port B, 8255 at 80H–83H. Control word = 1001 0000 = **90H**.

```
        MVI A, 90H      ; A input, B and C output, mode 0
        OUT 83H         ; write the control register
LOOP:   IN 80H          ; read switches (port A)
        OUT 81H         ; show on LEDs (port B)
        JMP LOOP
```

**Diagram:** draw it like this.

```
           D7-D0 <==========> [ data bus buffer ] ---- Group A control --> Port A (PA7-PA0) --> switches
  8085     RD, WR, A1, A0 --> [ read/write      ]                   \--> Port C upper
           IO/M + decoder --> CS   control logic ---- Group B control --> Port C lower
                                                                    \--> Port B (PB7-PB0) --> LEDs
```

### 4.3 8085 interrupts, RIM and SIM

| Interrupt | Priority | Maskable | Vector | Trigger |
| --- | --- | --- | --- | --- |
| **TRAP** | 1 | **No** | 0024H | Edge + level |
| **RST 7.5** | 2 | Yes | 003CH | Rising edge (latched) |
| **RST 6.5** | 3 | Yes | 0034H | Level |
| **RST 5.5** | 4 | Yes | 002CH | Level |
| **INTR** | 5 | Yes | **Non-vectored** (the device gives RST n or CALL on INTA̅) | Level |

**Software interrupts:** RST 0 to RST 7 → vector n × 8 (0000H … 0038H).

**Enabling:**
- `EI` / `DI` turn all of them on or off, except TRAP.
- Accepting an interrupt clears IE, so the ISR must execute `EI` again.

**SIM** (Set Interrupt Mask) uses the bits of A:

| D7 | D6 | D5 | D4 | D3 | D2 | D1 | D0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| SOD (serial bit) | SDE (serial enable) | x | R7.5 (reset the 7.5 flip-flop) | **MSE** (mask set enable) | M7.5 | M6.5 | M5.5 (1 = masked) |

**RIM** (Read Interrupt Mask) loads A with:

| D7 | D6 | D5 | D4 | D3 | D2 | D1 | D0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| SID (serial in) | I7.5 pending | I6.5 pending | I5.5 pending | **IE** | M7.5 | M6.5 | M5.5 |

**Examples:**

```
        MVI A, 08H      ; 0000 1000: MSE = 1, all masks 0 -> enable 7.5, 6.5, 5.5
        SIM
        EI

        MVI A, 0DH      ; 0000 1101: mask 7.5 and 5.5, keep 6.5 enabled
        SIM

        MVI A, 0C0H     ; 1100 0000: SDE = 1, SOD = 1 -> send a 1 on SOD
        SIM

        RIM             ; read status
        ANI 20H         ; D5: is RST 6.5 pending?
        JNZ SERVE65     ; yes -> handle it
```

**Multiple devices on INTR** (2025):
- A **74LS148 priority encoder** takes up to 8 requests, raises INTR, and outputs the 3-bit code XXX of the highest one.
- On INTA̅, a **74LS244 buffer** puts **11 XXX 111** on the data bus. That is the opcode of **RST XXX**, so the CPU jumps to XXX × 8.
- A programmable alternative is the **8259 PIC**: 8 devices, or 64 when cascaded.

### 4.4 8257 DMA controller (2025)

**DMA (direct memory access)** moves blocks of data between a device and memory **without the CPU**. The DMA controller takes over the buses.

**8257 features:**
- **4 channels**, each with **DRQ** (request in) and **DACK̅** (acknowledge out).
- Each channel has a 16-bit **address register** and a 16-bit **count register**:
  - the low 14 bits hold the number of bytes − 1 (up to 16 KB);
  - the top 2 bits hold the direction: **01 = write** (I/O → memory), **10 = read** (memory → I/O).
- A **mode set register:** D6 = TC stop, D3–D0 enable channels 3–0.
- Signals: **HRQ** (to HOLD), **HLDA**, **TC** (terminal count), **MARK** (every 128 bytes), AEN, plus MEMR̅, MEMW̅, IOR̅, IOW̅.

**Sequence:**
1. The CPU programs the address, count and mode.
2. The device raises **DRQ**.
3. The 8257 raises **HRQ**, which goes to the 8085's **HOLD**.
4. The 8085 floats its buses and raises **HLDA**.
5. The 8257 sends **DACK̅** and moves the bytes.
6. When the count is done, it raises **TC** and drops HRQ. The CPU takes the buses back.

**Transfer types:** burst mode (the whole block at once) or cycle stealing (one byte at a time).

**Example:** 1024 bytes from disk (channel 0) into memory at 4000H, with the 8257 at 50H–58H.
- Count = 1024 − 1 = 3FFH. With 01 for a write, the count register = **43FFH**.
- Mode = **41H** (TC stop + channel 0).

```
MVI A,00H / OUT 50H / MVI A,40H / OUT 50H   ; address 4000H
MVI A,FFH / OUT 51H / MVI A,43H / OUT 51H   ; count 43FFH
MVI A,41H / OUT 58H                         ; mode: start
```

```
   8085  HOLD <---- HRQ   8257   DRQ0 <---- disk
         HLDA ----> HLDA        DACK0 ----> disk
   address / data / MEMR, MEMW, IOR, IOW buses shared, TC = end of block
```

---

## Q5: 8086 programming (CO5)

**Asked so far:**

| Topic | Years |
| --- | --- |
| **Count positive/negative** | 2022, 2023, 2025, minor |
| Count even/odd | 2024 |
| **Assembly with C + software interrupts** | 2022, 2024, 2025 |
| Addressing modes | 2023, 2024 |
| Binary → BCD | 2025 |

**Must:** positive/negative (asked 4 times; even/odd is the same program with one line changed), assembly with C, and addressing modes.

### 5.1 Count positive and negative numbers (N 16-bit numbers)

```
DATA SEGMENT
    LIST  DW 5, -3, 0, 32767, -32768, 100, -1, 0, 7
    N     EQU 9
    POS   DW ?
    NEGC  DW ?
DATA ENDS
CODE SEGMENT
    ASSUME CS:CODE, DS:DATA
START:    MOV AX, DATA
          MOV DS, AX              ; initialise DS
          LEA SI, LIST            ; SI -> first number
          MOV CX, N               ; counter
          XOR BX, BX              ; positive count = 0
          XOR DX, DX              ; negative count = 0
NEXT:     MOV AX, [SI]            ; current number
          CMP AX, 0               ; signed compare with 0
          JL NEGATIVE             ; < 0
          JZ CONT                 ; = 0: neither (skip)
          INC BX                  ; > 0: positive
          JMP CONT
NEGATIVE: INC DX
CONT:     ADD SI, 2               ; next word
          LOOP NEXT               ; CX-1, repeat
          MOV POS, BX
          MOV NEGC, DX
          MOV AH, 4CH
          INT 21H                 ; exit to DOS
CODE ENDS
END START
```

Result for this list: POS = 4, NEGC = 3 (the two zeros are skipped). If your teacher counts 0 as positive, delete the `JZ CONT` line.

*Alternative test:* `ROL AX, 1` puts the sign bit into CF, then `JC NEGATIVE`.

### 5.2 Count even and odd numbers (2024)

The same skeleton. Only the test changes: **bit 0 = 0 means even**.

```
NEXT:     MOV AX, [SI]
          TEST AX, 0001H          ; check bit 0 (AND without storing)
          JZ EVEN                 ; bit 0 = 0 -> even
          INC DX                  ; odd count
          JMP CONT
EVEN:     INC BX                  ; even count
CONT:     ADD SI, 2
          LOOP NEXT
          MOV EVN, BX             ; (declare EVN DW ? and ODD DW ? in DATA)
          MOV ODD, DX
```

Emulator check: 4, 7, 0, 65535, 10, 33, 128 → even = 4, odd = 3. (`ROR AX, 1` + `JC ODD` also works.)

### 5.3 Assembly with C, and software interrupts (asked 3 times)

**Yes, assembly can be used with C.** It's done when part of a program must be fast or must touch hardware (ports, interrupts, registers), and the rest stays in readable C.

**(a) Inline assembly** with the `asm` keyword (Turbo C):

```c
#include <stdio.h>
int main() {
    int a = 10, b = 20, sum;
    asm {
        mov ax, a
        add ax, b
        mov sum, ax
    }
    printf("Sum = %d", sum);   /* Sum = 30 */
    return 0;
}
```

**(b) A separate .ASM module:**
- Write the procedure in an .ASM file, make it `PUBLIC`, and declare it `extern` in C.
- Assemble it with MASM/TASM, then link it with the C object file.
- Arguments come on the **stack**, read at [BP+4] and [BP+6]. The result goes back in **AX**. The name gets a leading underscore.

```
PUBLIC _add2
CODE SEGMENT
    ASSUME CS:CODE
_add2   PROC NEAR
        PUSH BP
        MOV BP, SP
        MOV AX, [BP+4]      ; x
        ADD AX, [BP+6]      ; + y
        POP BP
        RET                 ; result in AX
_add2   ENDP
CODE ENDS
END
```

In C: `extern int add2(int, int);` then `printf("%d", add2(10, 20));`.

**Software interrupts:**
- `INT n` calls the routine whose address sits in the **IVT** at **n × 4** (256 types, in the first 1 KB of memory).
- It pushes the flags, CS and IP, then jumps there. `IRET` returns.
- Programs use it to call **BIOS** and **DOS** services without knowing their addresses. The service is chosen by **AH**.

| Call | Service |
| --- | --- |
| INT 21H, AH = 01H | Read a key into AL |
| INT 21H, AH = 02H | Print the character in DL |
| INT 21H, AH = 09H | Print the string at DS:DX ending in `$` |
| INT 21H, AH = 4CH | Exit the program |
| INT 10H | BIOS video |
| INT 16H | BIOS keyboard |
| INT 3 | Breakpoint (debugging) |

```
DATA SEGMENT
    MSG DB 'Hello, JMI$'
DATA ENDS
CODE SEGMENT
    ASSUME CS:CODE, DS:DATA
START:  MOV AX, DATA
        MOV DS, AX
        MOV AH, 09H       ; DOS: print string
        LEA DX, MSG
        INT 21H
        MOV AH, 4CH       ; DOS: exit
        INT 21H
CODE ENDS
END START
```

### 5.4 8086 addressing modes

**The formulas:**
- **EA** (effective address) = [BX or BP] + [SI or DI] + displacement.
- **Physical address** = segment × 10H + EA.
- BP uses **SS** by default. The others use **DS**.

For the table, take DS = 2000H, SS = 3000H, BX = 0100H, BP = 0200H, SI = 0050H.

| Mode | Example | Operand / physical address |
| --- | --- | --- |
| Immediate | `MOV AX, 1234H` | data is in the instruction |
| Register | `MOV AX, BX` | in a register |
| Direct | `MOV AX, [5000H]` | 20000 + 5000 = **25000H** |
| Register indirect | `MOV AX, [BX]` | **20100H** |
| Based | `MOV AX, [BX+08H]` / `[BP+08H]` | **20108H** / **30208H** (SS) |
| Indexed | `MOV AX, [SI+08H]` | **20058H** |
| Based indexed | `MOV AX, [BX+SI]` | **20150H** |
| Based indexed + displacement | `MOV AX, [BX+SI+08H]` | **20158H** |
| String | `MOVSB` | DS:SI → ES:DI |
| I/O | `IN AL, 80H` (direct) / `IN AL, DX` (indirect) | port space |
| Implied | `CLC`, `STD` | no operand |

Plus the branch modes: intrasegment direct (`JMP label`), intrasegment indirect (`JMP BX`), and intersegment (far `JMP`/`CALL`, which changes CS too).

### 5.5 16-bit binary → BCD in 8086 (2025)

The idea: divide by 10 five times. The remainders are the digits, units first. Then pack two digits per byte.

```
        MOV AX, BIN           ; number (e.g. FFFFH = 65535)
        MOV BX, 10
        LEA SI, DIGITS        ; DIGITS DB 5 DUP(?)
        MOV CX, 5
NEXTD:  XOR DX, DX            ; DX:AX = number
        DIV BX                ; AX = quotient, DX = remainder (digit)
        MOV [SI], DL
        INC SI
        LOOP NEXTD
        MOV CL, 4
        MOV AL, DIGITS+1      ; tens
        SHL AL, CL
        OR  AL, DIGITS        ; tens:units
        MOV BCD, AL
        MOV AL, DIGITS+3      ; thousands
        SHL AL, CL
        OR  AL, DIGITS+2      ; thousands:hundreds
        MOV BCD+1, AL
        MOV AL, DIGITS+4      ; ten-thousands
        MOV BCD+2, AL
```

(Put this between the usual DATA/CODE skeleton, as in 5.1.)

FFFFH → 06 55 35, i.e. 065535.

**DIV, for reference:**
- `DIV BX`: DX:AX ÷ BX → quotient in AX, remainder in DX.
- `DIV BL`: AX ÷ BL → quotient in AL, remainder in AH.

---

## Last-minute sheet (read this in the morning)

**Numbers:**
- **8085:** 40 pins, +5 V, clock = crystal/2.
- **Memory:** 8085 has 64 KB (16 address lines); 8086 has 1 MB (20 lines).
- **8086:** queue 6 bytes; 9 flags.
- **8085 vectors:** TRAP 24H, 7.5 → 3CH, 6.5 → 34H, 5.5 → 2CH. RST n → n × 8.
- **8086 IVT:** type n at n × 4.

**Status codes (IO/M̅ S1 S0):**

| Cycle | IO/M̅ S1 S0 |
| --- | --- |
| Opcode fetch | 011 |
| Memory read | 010 |
| Memory write | 001 |
| I/O read | 110 |
| I/O write | 101 |

**T-states:**
- Machine cycles: opcode fetch 4, any other 3.
- Instructions: LDA/STA 13, SHLD/LHLD 16, IN/OUT 10.

**Delay:** N = (delay ÷ 0.5 µs) ÷ 24.
- 50 ms → 1047H
- 60 ms → 1388H
- 90 ms → 1D4CH

**Sort counters:** N − 1 = 012BH (300), 015DH (350), 018FH (400). Test 16-bit zero with `MOV A,D` / `ORA E`.

**The three tiny programs:**
1. Absolute value.
2. 00H at PORT1.
3. PORT2 shows 60H–8FH.

**8255 control words:** 80H = all ports output. 90H = A in, B and C out.

**SIM:** MSE = D3. 08H enables all three RSTs.

**RIM:** D3 = IE, D6–D4 = pending.

**8086 skeleton:** `MOV AX,DATA` / `MOV DS,AX` … `MOV AH,4CH` / `INT 21H`.

You've got this. The paper is predictable, and every answer is above. Do the hour-7 blank-paper test, then sleep.
