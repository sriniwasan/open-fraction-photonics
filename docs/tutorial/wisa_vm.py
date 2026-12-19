import math
import sys

class FractionBox:
  """Represents an exact Universal Fraction Box: (A + B*sqrt(2)) / C"""

  def __init__(self, a: int = 0, b: int = 0, c: int = 1):
    if c == 0:
      raise ZeroDivisionError("Denominator waveguide cannot be zero (C = 0).")
    if c < 0:
      a, b, c = -a, -b, -c
    self.a = int(a)
    self.b = int(b)
    self.c = int(c)

  def reduce(self) -> "FractionBox":
    """Cancels common harmonic divisors across A, B, and C."""
    if self.a == 0 and self.b == 0:
      return FractionBox(0, 0, 1)
    g = math.gcd(abs(self.a), abs(self.b), abs(self.c))
    return FractionBox(self.a // g, self.b // g, self.c // g)

  def add(self, other: "FractionBox") -> "FractionBox":
    num_a = self.a * other.c + other.a * self.c
    num_b = self.b * other.c + other.b * self.c
    den_c = self.c * other.c
    return FractionBox(num_a, num_b, den_c).reduce()

  def sub(self, other: "FractionBox") -> "FractionBox":
    num_a = self.a * other.c - other.a * self.c
    num_b = self.b * other.c - other.b * self.c
    den_c = self.c * other.c
    return FractionBox(num_a, num_b, den_c).reduce()

  def multiply(self, other: "FractionBox") -> "FractionBox":
    # (a1 + b1*sqrt(2)) * (a2 + b2*sqrt(2)) = (a1*a2 + 2*b1*b2) + (a1*b2 + b1*a2)*sqrt(2)
    num_a = (self.a * other.a) + (2 * self.b * other.b)
    num_b = (self.a * other.b) + (self.b * other.a)
    den_c = self.c * other.c
    return FractionBox(num_a, num_b, den_c).reduce()

  def invert(self) -> "FractionBox":
    """Computes exact reciprocal 1 / ((A + B*sqrt(2)) / C) = C*(A - B*sqrt(2)) / (A^2 - 2*B^2)."""
    if self.a == 0 and self.b == 0:
      raise ZeroDivisionError("Cannot invert a zero-intensity wave.")
    if self.b == 0:
      return FractionBox(self.c, 0, self.a).reduce()
    norm = (self.a * self.a) - (2 * self.b * self.b)
    if norm == 0:
      raise ZeroDivisionError("Singular norm encountered during inversion.")
    return FractionBox(self.c * self.a, -self.c * self.b, norm).reduce()

  def collapse(self, harm: "FractionBox") -> "FractionBox":
    """Replaces symbolic sqrt(2) channel B with active HARM rational ratio (p/q)."""
    if self.b == 0:
      return self.reduce()
    # (A + B*(p/q)) / C = (A*q + B*p) / (C*q)
    p, q = harm.a, harm.c
    num_a = (self.a * q) + (self.b * p)
    den_c = self.c * q
    return FractionBox(num_a, 0, den_c).reduce()

  def __str__(self) -> str:
    if self.b == 0:
      return f"{self.a}/{self.c}"
    sign = "+" if self.b >= 0 else "-"
    return f"({self.a} {sign} {abs(self.b)}√2)/{self.c}"


class WisaVM:
  """Wave Instruction Set Architecture (WISA v1.0) Virtual Machine."""

  def __init__(self):
    self.registers = {f"W{i}": FractionBox(0, 0, 1) for i in range(8)}
    self.registers["ACC"] = FractionBox(0, 0, 1)
    # Initial Pell convergent for sqrt(2): 3/2 (since 3^2 - 2*2^2 = +1)
    self.registers["HARM"] = FractionBox(3, 0, 2)
    self.registers["OUT"] = FractionBox(0, 0, 1)

    # Pell recurrence state (p_n / q_n)
    self.pell_p = 3
    self.pell_q = 2
    self.outputs = []

  def _parse_tokens(self, line: str) -> list[str]:
    code = line.split(";")[0].strip()
    if not code:
      return []
    return [tok.strip() for tok in code.replace(",", " ").split() if tok.strip()]

  def _get_reg(self, name: str) -> FractionBox:
    if name not in self.registers:
      raise ValueError(f"Unknown optical channel/register: '{name}'")
    return self.registers[name]

  def _set_reg(self, name: str, val: FractionBox):
    if name not in self.registers:
      raise ValueError(f"Unknown optical channel/register: '{name}'")
    self.registers[name] = val

  def run(self, source: str, max_cycles: int = 10000):
    lines = source.splitlines()
    labels = {}
    instructions = []

    # First pass: index branch labels
    for raw_line in lines:
      tokens = self._parse_tokens(raw_line)
      if not tokens:
        continue
      if tokens[0].endswith(":"):
        label_name = tokens[0][:-1]
        labels[label_name] = len(instructions)
        if len(tokens) > 1:
          instructions.append(tokens[1:])
      else:
        instructions.append(tokens)

    pc = 0
    cycles = 0

    while pc < len(instructions):
      if cycles >= max_cycles:
        raise RuntimeError(
            f"Execution exceeded max_cycles ({max_cycles}). Possible infinite"
            " resonance loop."
        )
      cycles += 1
      parts = instructions[pc]
      opcode = parts[0].upper()

      # --- A. Data Injection & Routing ---
      if opcode == "INJ":
        dest, nr, dr = parts[1], int(parts[2]), int(parts[3])
        self._set_reg(dest, FractionBox(nr, 0, dr))

      elif opcode == "INJR":
        dest, a, b, c = parts[1], int(parts[2]), int(parts[3]), int(parts[4])
        self._set_reg(dest, FractionBox(a, b, c))

      elif opcode == "MOV":
        dest, src = parts[1], parts[2]
        val = self._get_reg(src)
        self._set_reg(dest, FractionBox(val.a, val.b, val.c))

      elif opcode == "INV":
        reg = parts[1]
        self._set_reg(reg, self._get_reg(reg).invert())

      # --- B. Wave Arithmetic & Mixing ---
      elif opcode == "MIX":
        w1, w2 = self._get_reg(parts[1]), self._get_reg(parts[2])
        self.registers["ACC"] = w1.multiply(w2)

      elif opcode == "SUP":
        w1, w2 = self._get_reg(parts[1]), self._get_reg(parts[2])
        self.registers["ACC"] = w1.add(w2)

      elif opcode == "SUB":
        w1, w2 = self._get_reg(parts[1]), self._get_reg(parts[2])
        self.registers["ACC"] = w1.sub(w2)

      elif opcode == "ROT":
        w_cos, w_sin = parts[1], parts[2]
        nr, dr = int(parts[3]), int(parts[4])
        denom = (dr * dr) + (nr * nr)
        cos_frac = FractionBox((dr * dr) - (nr * nr), 0, denom)
        sin_frac = FractionBox(2 * nr * dr, 0, denom)

        x = self._get_reg(w_cos)
        y = self._get_reg(w_sin)
        self._set_reg(w_cos, x.multiply(cos_frac).sub(y.multiply(sin_frac)))
        self._set_reg(w_sin, x.multiply(sin_frac).add(y.multiply(cos_frac)))

      # --- C. Geometric Reduction & Irrational Collapse ---
      elif opcode == "RED":
        reg = parts[1]
        self._set_reg(reg, self._get_reg(reg).reduce())

      elif opcode == "STEP":
        target = parts[1].upper() if len(parts) > 1 else "HARM"
        if target != "HARM":
          raise ValueError(
              f"STEP only operates on HARM oscillator, got '{target}'"
          )
        # Advance Pell convergent: p_{n+1} = p_n + 2*q_n, q_{n+1} = p_n + q_n
        next_p = self.pell_p + 2 * self.pell_q
        next_q = self.pell_p + self.pell_q
        self.pell_p, self.pell_q = next_p, next_q
        self.registers["HARM"] = FractionBox(self.pell_p, 0, self.pell_q)

      elif opcode == "COL":
        reg = parts[1]
        collapsed = self._get_reg(reg).collapse(self.registers["HARM"])
        self._set_reg(reg, collapsed)

      # --- D. Control Flow (Non-Boolean Branching) ---
      elif opcode == "JRES":
        label = parts[1]
        if label not in labels:
          raise ValueError(f"Undefined branch label: '{label}'")
        acc = self.registers["ACC"].reduce()
        # Standing wave resonance: pure rational integer (B == 0 and Dr == 1)
        if acc.b == 0 and acc.c == 1:
          pc = labels[label]
          continue
          
      elif opcode == "JMP":
        label = parts[1]
        if label not in labels:
          raise ValueError(f"Undefined branch label: '{label}'")
        pc = labels[label]
        continue
        
      elif opcode == "JSLIP":
        label = parts[1]
        if label not in labels:
          raise ValueError(f"Undefined branch label: '{label}'")
        acc = self.registers["ACC"].reduce()
        # 1-cycle Pell phase slip: |Nr^2 - 2*Dr^2| == 1
        if acc.b == 0 and abs((acc.a * acc.a) - 2 * (acc.c * acc.c)) == 1:
          pc = labels[label]
          continue

      elif opcode == "READ":
        # Supports 'READ OUT, W1' or 'READ W1'
        src = parts[2] if len(parts) > 2 else parts[1]
        val = self._get_reg(src).reduce()
        self.registers["OUT"] = val
        self.outputs.append((src, str(val)))
        print(f"[OUT <- {src}] {val}")

      elif opcode == "HALT":
        print(f"HALT reached after {cycles} optical cycles.")
        break

      else:
        raise ValueError(f"Unknown WISA opcode: '{opcode}'")

      pc += 1


if __name__ == "__main__":
  if len(sys.argv) < 2:
    print("Usage: python wisa_vm.py <program.wisa>")
    sys.exit(1)

  with open(sys.argv[1], "r", encoding="utf-8") as f:
    program_source = f.read()

  vm = WisaVM()
  vm.run(program_source)
