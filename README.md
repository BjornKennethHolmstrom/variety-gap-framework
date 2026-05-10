# Variety Gap Framework – Simulation Code

This repository contains the Python scripts that generate the figures for the article:

**"Objective Functions as Observation Architectures: A Cybernetic Framework for Institutional Observability"**

*Submitted to Kybernetes (2026)*

The paper argues that a governance system's objective function is structurally an observation channel. The dimensionality of that channel determines what the system can perceive—and what it becomes blind to.

## Repository Structure

```
.
├── README.md
├── requirements.txt
├── LICENSE                # MIT (code)
├── LICENSE-FIGURES        # CC BY-SA 4.0 (figures)
├── figure1_objective_as_observation.py
├── figure2_variety_gap_dynamics.py
├── figure3_commons_simulation.py
└── outputs/               # generated figures (.svg, .pdf, .png, .eps, .tif)
```

The TIF files are not stored because of their size, but they can be produced quickly by running the scripts with tif in the format list

## Requirements

- Python 3.9+
- NumPy
- Matplotlib

Install the exact versions used:

```bash
pip install -r requirements.txt
```

## Usage

Each script is self-contained. Run them from the repository root:

```bash
python figure1_objective_as_observation.py
python figure2_variety_gap_dynamics.py
python figure3_commons_simulation.py
```

The scripts produce figures in `outputs/` in SVG, PDF, EPS, and TIF formats. Figure 3 uses a fixed random seed for reproducibility; the exact numerical results may vary slightly across platforms, but the qualitative pattern (collapse vs. stabilisation) is robust.

## Article Abstract

> This paper argues that a governance system's objective function is structurally identical to an observation channel: it selects which dimensions of reality the system can perceive and, by omission, designates the rest as invisible. The paper applies Ashby's Law of Requisite Variety to the architecture of institutional value, formalising the relationship between what a system optimises for and what it becomes blind to. The framework is illustrated through a simulated commons governance scenario comparing one-dimensional and multi-dimensional value architectures.

## License

- **Code**: MIT License (see `LICENSE`)
- **Figures and documentation**: Creative Commons Attribution-ShareAlike 4.0 International (see `LICENSE-FIGURES`)

## Citation

If you use this code or the figures in your own work, please cite:

```bibtex
@article{holmstrom2026objective,
  title   = {Objective Functions as Observation Architectures:
             A Cybernetic Framework for Institutional Observability},
  author  = {Holmström, Björn Kenneth},
  journal = {Kybernetes},
  year    = {2026},
  note    = {Submitted}
}
```

## Contact

For questions or collaboration: [your email or website]

