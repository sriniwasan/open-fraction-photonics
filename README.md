[![DOI](https://zenodo.org/badge/github/1433450685.svg)](https://doi.org/10.5281/zenodo.24922289)

# OpenFractionPhotonics

An open-source computing architecture designed to bypass Boolean algebra, eliminate rounding precision errors using exact fractions, and achieve electromagnetic immunity through light-frequency domain processing.

## 🌟 The Vision

Modern computing is bottle-necked by constraints inherited from the mid-20th century. By forcing all mathematics into binary (1 and 0) configurations governed by Boolean logic gates, we introduce switching overhead, floating-point rounding drift, and sensitivity to Electromagnetic Interference (EMI).

Inspired by early microprocessors like the Z80, this project explores a **Non-Von Neumann, Non-Boolean Photonic Architecture** that models mathematical operations using optical wave physics and exact fractions.

Published openly to establish prior art and encourage collaborative research, this project uses strong reciprocal open-hardware terms (`CERN-OHL-S-2.0`) so derived hardware designs and modifications remain openly shareable.

---

## 🛠️ The Four Pillars of the Architecture

### I. Beyond Boolean Algebra
Traditional microprocessors require massive arrays of electronic transistors (AND/OR gates) and clock cycles to process numbers. **OpenFractionPhotonics** explores **Frequency-Domain Analog Wave Physics**, mapping values to light wavelengths (frequencies) and intensities so interactions occur through physical wave propagation rather than binary logic gate switching.

### II. Exact Rational Precision (No Decimals)
To avoid the rounding errors found in standard binary floating-point arithmetic (e.g., `0.1 + 0.2 = 0.30000000000000004`), this architecture models values as **Pure Fractions** ($\frac{\text{Numerator}}{\text{Denominator}}$):
- Numerator and denominator channels are represented as distinct optical signals.
- Fraction reduction is conceptualized using resonant optical structures/grids designed to filter or select reduced ratios without decimal truncation.

### III. Electromagnetic Immunity (EMF Free)
Unlike electrons moving through copper traces, uncharged photons moving through dielectric waveguides (such as glass or silicon nitride) do not interact directly with external magnetic or electric fields in the same way electrons do. This makes optical approaches attractive to study for environments with heavy EMI:
- Space exploration and satellite avionics.
- Medical diagnostic rooms (e.g., near MRI equipment).
- Critical defense and high-voltage industrial grids.

### IV. Open Hardware & Prior Art
This architecture is published openly to establish **Prior Art** under the **CERN Open Hardware Licence Version 2 - Strongly Reciprocal (`CERN-OHL-S-2.0`)**. Parties may study, build upon, and manufacture designs under the license terms, while sharing covered modifications and complete design sources under the same reciprocal terms.

---

## 📐 Conceptual System Diagram

```text
    [ HOST CPU / DIGITAL INTERFACE ]
                  │
                  ▼ (Binary Data Inputs)
    ┌──────────────────────────────────────────────┐
    │ 1. OPTOELECTRONIC INJECTOR ARRAY             │
    │    Converts integers into distinct light     │
    │    frequencies (colors) and intensities.     │
    └─────────────────────┬────────────────────────┘
                          │
                          ▼ (Waveguides)
    ┌──────────────────────────────────────────────┐
    │ 2. NONLINEAR PHOTONIC CORE                   │
    │    Performs calculations via                 │
    │    wavelength mixing and wave interactions.  │
    └─────────────────────┬────────────────────────┘
                          │
                          ▼ (Unsimplified Light Waves)
    ┌──────────────────────────────────────────────┐
    │ 3. GEOMETRIC REDUCER (Self-Simplification)   │
    │    Resonator loops force waves to filter     │
    │    themselves down to a reduced fractional   │
    │    state.                                    │
    └─────────────────────┬────────────────────────┘
                          │
                          ▼ (Fractional Output)
    ┌──────────────────────────────────────────────┐
    │ 4. RECEIVER MATRIX                           │
    │    Photodiode sensors map light back into    │
    │    data structures for readout.              │
    └──────────────────────────────────────────────┘
```
## 🤝 How to Contribute

This project is in its structural infancy and welcomes architects, physicists, open-source chip designers, and hobbyists alike. We are actively seeking contributions in the following domains:

1. **Hardware Description (VHDL/Verilog):** Designing initial logical instruction blocks for the optoelectronic interface.
2. **Optical Simulation:** Mapping out geometric fraction grid-routing paths using open-source design software like KLayout.
3. **Mathematical Refinement:** Optimizing the optical frequency-mixing parameters for complex rational operations.

## 🧮 Architectural Walkthrough: Multiplication Example

To demonstrate how the system bypasses Boolean loops, here is the mechanical process for calculating exactly: 

$$\frac{1}{2} \times \frac{2}{3} = \frac{2}{6} \rightarrow \text{Self-Reduces to} \rightarrow \frac{1}{3}$$

1. **Injection Phase:** The digital host interface sends two fraction pairs to the laser array. 
   * Fraction 1 ($\frac{1}{2}$): Numerator $N_1$ fires at Wavelength $\lambda_A$ (Intensity = 1). Denominator $D_1$ fires at Wavelength $\lambda_B$ (Intensity = 2).
   * Fraction 2 ($\frac{2}{3}$): Numerator $N_2$ fires at Wavelength $\lambda_A$ (Intensity = 2). Denominator $D_2$ fires at Wavelength $\lambda_B$ (Intensity = 3).

2. **Calculation Phase (The Core):** The signals travel down parallel optical tracks. Because multiplication of fractions is simply $(N_1 \times N_2) / (D_1 \times D_2)$, the paths channel the $N$ waves into one optical mixing crystal and the $D$ waves into another. The natural physics of the crystal structure combines the intensities instantly without clock cycles, yielding an intermediate unsimplified output state of:
   * Numerator Intensity   = 2
   * Denominator Intensity = 6

3. **Geometric Reduction Phase:** The unsimplified signals are routed into a micro-ring resonator matrix calibrated to fractional divisions. Because the ratio of $2:6$ shares a common divisor, the wave peaks structurally interfere with the physical perimeter of the loop. The unreduced properties cancel out, forcing only the maximally resonated, simplest structural state to emerge:
  * Final Output: Numerator Intensity = 1, Denominator Intensity = 3.
The operation completes at the speed of light, producing a perfectly exact fraction with zero floating-point approximation drift.

## Documentation & Tutorials

Explore the guides, tutorials, and experiments in [the documentation index](docs/README.md).

## License

Licensed under **CERN-OHL-S-2.0**. See [LICENSE.txt](LICENSE.txt) for the full license text.
 

