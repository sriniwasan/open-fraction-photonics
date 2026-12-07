> *OpenFractionPhotonics — Exact Rational (Fraction-Based) Photonic Computing Architecture*  
> *Copyright (c) 2026 sriniwasan* | *Original Source:* https://github.com/sriniwasan/open-fraction-photonic
> *License:* CERN-OHL-S-2.0 — Retain this copyright, source URL, and modification history in all forks, derivatives, and implementations


# Concepts & Motivation: From Two-State Logic to Photonic Fractions

This document introduces the foundational concepts behind **OpenFractionPhotonics**, contrasting conventional two-state digital logic with wave-based optical computation and exact rational arithmetic.

---

## 1. From Two-State Logic to Wave Physics

Conventional digital computing groups electrical signals into two primary states—`0` and `1`—using switched transistors and Boolean gates. While two-state abstraction makes digital noise margins straightforward, it forces every mathematical operation through discrete logic steps and clock cycles.

Wave-based computing expands the physical degrees of freedom available to represent and process information:

- **Amplitude (Intensity):** The strength or height of a wave, which can represent numeric magnitudes or channel weights.
- **Frequency and Wavelength:** In a given optical medium, wave speed $v$, frequency $f$, and wavelength $\lambda$ are linked by $v = f\lambda$. Distinct frequencies or wavelengths allow multiple channels to propagate simultaneously along the same waveguide.
- **Phase:** The relative position of a wave within its oscillation cycle, allowing waves to reinforce (`SUP`) or cancel (`SUB`) through physical interference.

In **OpenFractionPhotonics**, we explore how these wave properties—paired with exact rational fractions ($\frac{\text{Numerator}}{\text{Denominator}}$) and resonant reduction—can model arithmetic without binary floating-point rounding drift.

---

## 2. Why Exact Fractions Instead of Floating-Point Decimals?

Standard binary floating-point formats (such as IEEE 754) approximate continuous values using powers of two. Simple base-10 fractions like $\frac{1}{10}$ or $\frac{1}{3}$ cannot be represented exactly in finite binary digits:

$$\frac{1}{10} + \frac{2}{10} \approx 0.30000000000000004$$

Over iterative scientific, geometric, or control calculations, these tiny truncation errors accumulate into measurable drift.

By keeping numbers in **Pure Fraction Form**:

$$X = \frac{N_r}{D_r}$$

- **Numerator ($N_r$) and Denominator ($D_r$)** travel as separate, coupled optical channels rather than being divided prematurely into an approximate decimal.
- **Exact Closure:** Addition, subtraction, multiplication, and inversion ($N_r \leftrightarrow D_r$) remain exact rational operations at every intermediate stage.

---

## 3. Mapping Fractions to Optical Hardware

To bridge mathematical fractions and physical waveguides, the architecture separates computation into four stages (detailed in [`README.md`](../README.md) and [`WISA.md`](../WISA.md)):

| Architectural Stage | Physical Mechanism | Role in Fraction Processing |
| :--- | :--- | :--- |
| **1. Optoelectronic Injector** | Calibrated laser sources | Encodes integer inputs into distinct optical channels for Numerator ($N_r$) and Denominator ($D_r$). |
| **2. Nonlinear Photonic Core** | Wave mixing and phase interference | Executes multiplication (`MIX`), addition (`SUP`), and subtraction (`SUB`) via optical wave interactions. |
| **3. Geometric Reducer** | Coupled micro-ring resonators | Filters common harmonic divisors so ratios settle toward lowest terms (`RED`). |
| **4. Receiver Matrix** | Photodiode sensor array | Captures final channel intensities as exact integer pairs $(N_r, D_r)$ for host readout (`READ`). |

### Handling Irrational Roots Without Decimals
For values involving square roots such as $\sqrt{2}$, **OpenFractionPhotonics** uses a symbolic **Universal Fraction Box** representation:

$$V = \frac{A + B\sqrt{2}}{C}$$

Rather than approximating $\sqrt{2} \approx 1.41421356\dots$ up front, the $A$ (rational) and $B$ (root) tracks stay separate during mixing and only collapse (`COL`) against a Pell convergent ratio in the `HARM` register (e.g., $\frac{7}{5}, \frac{17}{12}, \frac{99}{70}$) at final readout.

---

## 4. Physical Trade-Offs & Open Engineering Questions

Because physical wave systems behave differently from thresholded binary electronics, contributors should keep key engineering constraints in mind:

1. **Dynamic Range & Detector Resolution:** Encoding integers as optical intensity levels requires high linearity and low sensor noise so adjacent integer levels (e.g., $N_r = 14$ vs. $N_r = 15$) remain distinguishable.
2. **Crosstalk & Dispersion:** Multi-wavelength channels inside silicon nitride or glass waveguides require careful spacing and phase control to prevent unintended interference.
3. **Resonator Tuning:** Designing passive or tunable micro-ring structures that reliably isolate greatest common divisors (GCDs) across wide numerator/denominator ranges is an active simulation problem.

---

## 5. Suggested Next Steps for Readers

- **Review the Instruction Set:** Read [`WISA.md`](../WISA.md) to see how optical wave operations map to assembly opcodes (`INJ`, `MIX`, `SUP`, `RED`, `COL`).
- **Build & Test in Software:** Explore the `/tutorials` directory (coming next) to simulate exact fraction boxes and WISA programs in Python before modeling waveguide layouts in **KLayout**.
