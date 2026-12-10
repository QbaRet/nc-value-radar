# nc-value-radar

[![CI](https://github.com/QbaRet/nc-value-radar/actions/workflows/ci.yml/badge.svg)](https://github.com/QbaRet/nc-value-radar/actions/workflows/ci.yml)

Weekly screener that ranks sWIG80 and liquid NewConnect stocks by how likely they are to be
*temporarily* undervalued. It does not forecast prices. It combines valuation and market
features with LLM-scored ESPI/EBI company announcements in a gradient-boosted ranking model.

Status: early development. See [docs/ROADMAP.md](docs/ROADMAP.md).

## Development

Requires [uv](https://docs.astral.sh/uv/).

```bash
uv sync
pre-commit install
uv run pytest
```

## Disclaimer

Educational project. Nothing here is investment advice.
