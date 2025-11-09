# uv-ruff-example
uv Ruff example

## Initialize

### Setup

```bash
uv init --app --python 3.12
```

### Add

```bash
uv add numpy
```

```bash
uv add --dev ruff
```

```bash
uv run ruff check .
```

```bash
uv run ruff check --fix .
```

```bash
uv run ruff format .
```

### Sync

```bash
uv sync
```

### Activate venv (if not using `uv run`)

```bash
source .venv/bin/activate
```

```bash
python main.py
```

```bash
deactivate
```

## Run

```bash
uv run python main.py
```
