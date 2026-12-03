# LudoSpectra

**Discover games. Understand players.**

LudoSpectra is a source-available ML/NLP platform designed for intelligent game discovery, personalized recommendations, and player feedback analysis.

![Python](https://img.shields.io/badge/Python-3.12%2B-blue)
[![License](https://img.shields.io/badge/License-PolyForm%20Noncommercial-blue)](LICENSE)
![Status](https://img.shields.io/badge/Status-Early%20Development-orange)
[![CI](https://github.com/thereisnouser/ludospectra/actions/workflows/ci.yml/badge.svg)](https://github.com/thereisnouser/ludospectra/actions/workflows/ci.yml)

## Overview

LudoSpectra aims to transform unstructured game descriptions, metadata, and player reviews into actionable insights through machine learning and natural language processing.

The platform is designed for both players and game developers.

## Planned Capabilities

- **Game Discovery** — intelligent search based on gameplay mechanics and semantic similarity.
- **Player Insights** — extraction of recurring feedback, gameplay issues, and player preferences.
- **Game Comparison** — structured comparison of game characteristics.
- **Recommendations** — personalized game recommendations.
- **Intelligent Assistant** — evidence-grounded answers and explanations.

## Engineering Principles

- Reproducible machine learning experiments.
- Data-driven model selection and evaluation.
- Transparent benchmarks and documented limitations.
- Modular, maintainable architecture.
- Automated testing and continuous integration.

## Project Status

LudoSpectra is currently in its foundation stage.

The initial Python package, dependency management, and automated smoke tests are implemented. Data pipelines, ML models, and application interfaces are under development.

## Getting Started

Requirements:

- Python 3.12
- [uv](https://docs.astral.sh/uv/)

```bash
git clone https://github.com/thereisnouser/ludospectra.git
cd ludospectra
uv sync --locked
```

## Development

```bash
uv run ruff check .
uv run ruff format --check .
uv run pytest
uv lock --check
```

## License

LudoSpectra is licensed under the PolyForm Noncommercial License 1.0.0.

Noncommercial use, modification, and redistribution are permitted under the terms of the license.

Commercial use outside the permitted purposes requires separate authorization from the copyright holder.

For commercial licensing inquiries, please contact the project maintainer.

See [LICENSE](LICENSE) and [NOTICE](NOTICE) for details.