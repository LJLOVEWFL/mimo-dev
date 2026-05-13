# MiMo Dev

AI-powered coding assistant CLI built on **Xiaomi MiMo API**.

A lightweight command-line tool for developers — explain, review, refactor, generate, translate, fix, and test code using MiMo's large language models.

## Features

| Command | Description |
|---------|-------------|
| `mimo-dev explain <file>` | Explain what code does, step by step |
| `mimo-dev review <file>` | Code review with bug/security/performance analysis |
| `mimo-dev refactor <file>` | Suggest refactoring improvements |
| `mimo-dev generate <desc>` | Generate code from natural language description |
| `mimo-dev translate <file> --to <lang>` | Translate code between programming languages |
| `mimo-dev fix <file> --error <msg>` | Fix code errors with AI diagnosis |
| `mimo-dev test <file>` | Generate unit tests |
| `mimo-dev chat` | Interactive coding chat |

## Quick Start

```bash
# Install
pip install -e .

# Configure API key
cp .env.example .env
# Edit .env and set MIMO_API_KEY

# Use
mimo-dev explain hello.py
mimo-dev review src/app.py --lang python
mimo-dev generate "a REST API with FastAPI for todo list" --lang python
mimo-dev translate old.js --to python
mimo-dev fix broken.py --error "TypeError: cannot unpack"
mimo-dev test utils.py
```

## Supported Languages

Python, JavaScript, TypeScript, Java, Go, Rust, C/C++, C#, Ruby, PHP, Swift, Kotlin, Bash, SQL, and more. Language is auto-detected from file extension, or override with `--lang`.

## As a Library

```python
import asyncio
from mimo_dev.client import ask

async def main():
    result = await ask("Write a binary search in Python")
    print(result)

asyncio.run(main())
```

## Tech Stack

- Python 3.10+
- httpx (async HTTP client)
- Xiaomi MiMo V2.5 API

## License

MIT
