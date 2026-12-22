# Spurs Math Framework

<p align="center">
  <strong>A lightweight, zero-dependency mathematical toolbox for Python.</strong><br>
  Arithmetic · Number theory · Geometry · Statistics · Units · Trigonometry · Constants
</p>

Spurs collects useful mathematical operations behind a small, consistent API. It is designed as an approachable general-purpose toolbox—not a replacement for highly optimized numerical packages such as NumPy or SciPy.

## Quick start

Install from a local checkout:

```bash
python -m pip install -e .
```

Then use the framework:

```python
from spurs import GeneralBasic, Length, Trigonometry, BasicStatistics

maths = GeneralBasic()
print(maths.prime_factors(360))       # [2, 2, 2, 3, 3, 5]
print(Length().convert("km", "m", 2.5))  # 2500.0
print(Trigonometry().sin(30, deg=True))
print(BasicStatistics().mean([2, 4, 6]))  # 4.0
```

## Modules

| Module | Includes |
|---|---|
| `algebra` | Logarithms and algebraic utilities |
| `basics` | Arithmetic, number theory, combinatorics, sequences |
| `array` | Element-wise list operations |
| `constants` | Mathematical, physical, and astronomical constants |
| `conversion` | Length, mass, time, area, volume, temperature, and more |
| `geometry` | Shape properties and coordinate calculations |
| `helpers` | Simple numerical checks |
| `statistics` | Central tendency and dispersion |
| `trig` | Trigonometric, inverse, and hyperbolic functions |

See [API.md](API.md) for the current API reference and [CHANGELOG.md](CHANGELOG.md) for release history.

## Development

Run the test suite from the repository root:

```bash
python -m unittest discover -s tests -v
```

Spurs uses only the Python standard library. Contributions and bug reports are welcome.

## Background

Spurs is the next generation of Clawpy, the author's first mathematical framework. It was developed by hand as a learning and engineering project.
