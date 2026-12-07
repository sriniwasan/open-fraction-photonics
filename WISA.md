> *OpenFractionPhotonics — Exact Rational (Fraction-Based) Photonic Computing Architecture*  
> *Copyright (c) 2026 sriniwasan* | *Original Source:* https://github.com/sriniwasan/open-fraction-photonics
> *License:* CERN-OHL-S-2.0 — Retain this copyright, source URL, and modification history in all forks, derivatives, and implementations

# WISA: Wave Instruction Set Architecture (v0.1 Draft)

**WISA** (Wave Instruction Set Architecture) is the low-level assembly language and hardware command specification for **OpenFractionPhotonics**. 

Unlike traditional processors (such as the Z80 or x86) that manipulate binary bits (`0` and `1`) using Boolean logic gates (`AND`, `OR`, `XOR`), WISA routes **Fractional Wave Packets** through **Optical Channels** and **Resonator Loops**.

---

## 1. Wave Registers (Optical Channels)

In a photonic wave processor, registers are not static electronic flip-flops—they are dedicated **waveguide loops** that circulate active light frequencies and intensities representing `(A, B, C)` or `(Nr, Dr)` states.

| Register | Name | Hardware Role |
| :--- | :--- | :--- |
| **`W0` – `W7`** | General Wave Channels | Active optical loops holding Numerator (`Nr`) and Denominator (`Dr`) wave states. |
| **`ACC`** | Interference Accumulator | The primary nonlinear mixing chamber where wave operations collect their output. |
| **`HARM`** | Harmonic Precision Register | Stores the active Pell convergent ratio (e.g., `99/70`) used to collapse irrational roots (\(\sqrt{2}\)). |
| **`OUT`** | Photodiode Readout Matrix | Final sensor array that captures simplified wave intensities for external readout. |

---

## 2. Core WISA Opcodes

Every WISA assembly instruction corresponds to a physical optical interaction inside the photonic core.

### A. Data Injection & Routing

| Opcode | Syntax | Optical Physics Action | Mathematical Equivalent |
| :--- | :--- | :--- | :--- |
| **`INJ`** | `INJ W1, Nr, Dr` | **Inject:** Fires calibrated lasers into channel `W1` with Numerator `Nr` and Denominator `Dr`. | `W1` = $\frac{Nr}{Dr}$ |
| **`INJR`** | `INJR W1, A, B, C` | **Inject Root Box:** Loads a Universal Fraction Box into `W1` across rational and \(\sqrt{2}\) tracks. | `W1` = $\frac{A + B\sqrt{2}}{C}$ |
| **`MOV`** | `MOV W2, W1` | **Optical Switch:** Routes the wave state from channel `W1` into channel `W2` via directional coupler. | `W2` = `W1` |
| **`INV`** | `INV W1` | **Track Swap:** Physically crosses the Numerator and Denominator waveguide tracks. | `W1` = $\frac{1}{W1}$ |

### B. Wave Arithmetic & Mixing

| Opcode | Syntax | Optical Physics Action | Mathematical Equivalent |
| :--- | :--- | :--- | :--- |
| **`MIX`** | `MIX W1, W2` | **Nonlinear Mix:** Channels `W1` and `W2` through a nonlinear crystal to multiply wave intensities. | `ACC` = `W1` × `W2` |
| **`SUP`** | `SUP W1, W2` | **Superpose:** Equalizes denominator tracks and interferes numerator waves constructively. | `ACC` = `W1` + `W2` |
| **`SUB`** | `SUB W1, W2` | **Phase-Invert Superpose:** Shifts `W2` phase by \(\pi\) radians (180°) and interferes with `W1`. | `ACC` = `W1` − `W2` |
|  **`ROT`** | `ROT W1, W2, Nr, Dr` | **Phase Rotate (MZI):** Splits `W1` (Cosine/Real) and `W2` (Sine/Imaginary) through a Mach-Zehnder Interferometer calibrated to rational slope t = Nr / Dr. | `cos(θ)` = `(Dr² − Nr²)` / `(Dr² + Nr²)`, `sin(θ)` = `(2·Nr·Dr)` / `(Dr² + Nr²)` |
### C. Geometric Reduction & Irrational Collapse

| Opcode | Syntax | Optical Physics Action | Mathematical Equivalent |
| :--- | :--- | :--- | :--- |
| **`RED`** | `RED W1` | **Geometric Reduce:** Passes `W1` through micro-ring resonators to cancel common harmonic divisors. | Simplify $\frac{Nr}{Dr}$ via GCD |
| **`STEP`** | `STEP HARM` | **Pell Beat Step:** Advances the irrational reference oscillator by one 1-cycle phase slip. | `3/2` → `7/5` → `17/12` |
| **`COL`** | `COL W1` | **Harmonic Collapse:** Mixes symbolic root channels (`B√2`) with `HARM` into a single `Nr/Dr` wave. | `(A, B, C)` $\rightarrow \frac{Nr}{Dr}$ |

### D. Control Flow (Branching & Control Flow)
Instead of checking binary `ZERO` or `CARRY` flags, WISA branches based on **physical wave resonance**.

| Opcode | Syntax | Optical Trigger Condition |
| :--- | :--- | :--- |
| **`JRES`** | `JRES label` | **Jump on Resonance:** Branches if ACC reduces to a rational wave (B == 0) with unit denominator (Dr == 1). |
| **`JMP`**  | `JMP  label`  | **Unconditional Jump:** Directs execution unconditionally to label without evaluating a wave condition. |
| **`JSLIP`** | `JSLIP label` | **Jump on Phase Slip:** Branches if waves miss resonance by a 1-cycle beat (used for iterative refinement). |
| **`READ`** | `READ OUT, W1` | **Photodiode Capture:** Measures final wave intensities on the output sensor matrix. |
| **`HALT`** | `HALT` | **Extinguish:** Shuts down laser injectors and clears active waveguide loops. |

---

## 3. Sample WISA Assembly Program (`.wisa`)

### Example A: Exact Irrational Wave Multiplication
Below is a complete program calculating $\left(\frac{1 + \sqrt{2}}{2}\right) \times \sqrt{2}$ with zero floating-point decimals:

```text
; Program: Exact Irrational Wave Multiplication
; Calculates ((1 + √2) / 2) * √2

INJR W1, 1, 1, 2     ; Load (1 + 1√2) / 2 into Wave Channel W1
INJR W2, 0, 1, 1     ; Load (0 + 1√2) / 1 into Wave Channel W2
MIX  W1, W2          ; Nonlinear crystal multiplies waves -> ACC = (2 + 1√2) / 2
RED  ACC             ; Geometric reducer checks 3-way GCD -> remains (2 + 1√2) / 2
STEP HARM            ; Step Pell oscillator to target harmonic (e.g., 99/70)
COL  ACC             ; Collapse symbolic root with HARM -> (2*70 + 99) / (2*70) = 239/140
RED  ACC             ; Final resonator reduction -> 239/140
READ OUT, ACC        ; Output exact Numerator=239, Denominator=140 to sensor matrix
HALT                 ; End execution
```
### Example B: Exact Rational Trigonometry (`ROT`)
Below is a program rotating a unit wave `(W1 = 1/1, W2 = 0/1)` by rational slope `t = 1/2` (which corresponds to `cos(θ) = 3/5` and `sin(θ) = 4/5`):

```text
; Program: Exact Rational Wave Rotation (3-4-5 Triangle)
; Uses slope t = 1/2 -> cos(θ) = 3/5, sin(θ) = 4/5

INJ  W1, 1, 1        ; Load Cosine (X) wave channel = 1/1
INJ  W2, 0, 1        ; Load Sine (Y) wave channel = 0/1
ROT  W1, W2, 1, 2    ; Rotate (W1, W2) via Mach-Zehnder Interferometer with slope t = 1/2
RED  W1              ; Reduce Cosine channel -> W1 = 3/5
RED  W2              ; Reduce Sine channel   -> W2 = 4/5
READ OUT, W1         ; Output exact Cosine = 3/5
READ OUT, W2         ; Output exact Sine   = 4/5
HALT                 ; End execution
```
---

## 4. Open Contributor Tasks for WISA
- **Beginner Track (Software Emulator):** Use the Python interpreter (`wisa_vm.py`) that reads `.wisa` text files line-by-line and executes them using the Python WISA virtual machine from `docs/tutorial`.
* **Advanced Track (Optical Hardware Mapping):** Model the `RED` (Geometric Reduce) and `INV` (Waveguide Track Swap) opcodes as physical silicon nitride layouts in **KLayout**.

