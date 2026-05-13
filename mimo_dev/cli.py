"""CLI entry point for mimo-dev."""

from __future__ import annotations

import argparse
import asyncio
import sys
from pathlib import Path

from mimo_dev.client import ask, read_file
from mimo_dev import prompts


def detect_lang(file_path: str) -> str:
    """Detect programming language from file extension."""
    ext = Path(file_path).suffix.lower()
    mapping = {
        ".py": "python", ".js": "javascript", ".ts": "typescript",
        ".java": "java", ".go": "go", ".rs": "rust", ".rb": "ruby",
        ".c": "c", ".cpp": "cpp", ".h": "c", ".hpp": "cpp",
        ".cs": "csharp", ".php": "php", ".swift": "swift", ".kt": "kotlin",
        ".sh": "bash", ".sql": "sql", ".html": "html", ".css": "css",
        ".json": "json", ".yaml": "yaml", ".yml": "yaml", ".md": "markdown",
    }
    return mapping.get(ext, "text")


async def cmd_explain(args) -> None:
    code = read_file(args.file)
    lang = args.lang or detect_lang(args.file)
    prompt = prompts.EXPLAIN.format(code=code, lang=lang)
    print(f"Explaining {args.file} ({lang})...\n")
    result = await ask(prompt)
    print(result)


async def cmd_review(args) -> None:
    code = read_file(args.file)
    lang = args.lang or detect_lang(args.file)
    prompt = prompts.REVIEW.format(code=code, lang=lang)
    print(f"Reviewing {args.file} ({lang})...\n")
    result = await ask(prompt)
    print(result)


async def cmd_refactor(args) -> None:
    code = read_file(args.file)
    lang = args.lang or detect_lang(args.file)
    prompt = prompts.REFACTOR.format(code=code, lang=lang)
    print(f"Refactoring {args.file} ({lang})...\n")
    result = await ask(prompt)
    print(result)


async def cmd_generate(args) -> None:
    lang = args.lang or "python"
    prompt = prompts.GENERATE.format(description=args.description, lang=lang)
    print(f"Generating {lang} code...\n")
    result = await ask(prompt)
    print(result)


async def cmd_translate(args) -> None:
    code = read_file(args.file)
    from_lang = args.lang or detect_lang(args.file)
    prompt = prompts.TRANSLATE.format(code=code, from_lang=from_lang, to_lang=args.to)
    print(f"Translating {args.file} from {from_lang} to {args.to}...\n")
    result = await ask(prompt)
    print(result)


async def cmd_fix(args) -> None:
    code = read_file(args.file)
    lang = args.lang or detect_lang(args.file)
    error = args.error or "No error message provided"
    prompt = prompts.FIX.format(code=code, lang=lang, error=error)
    print(f"Fixing {args.file} ({lang})...\n")
    result = await ask(prompt)
    print(result)


async def cmd_test(args) -> None:
    code = read_file(args.file)
    lang = args.lang or detect_lang(args.file)
    prompt = prompts.TEST.format(code=code, lang=lang)
    print(f"Generating tests for {args.file} ({lang})...\n")
    result = await ask(prompt)
    print(result)


async def cmd_chat(args) -> None:
    """Interactive chat mode."""
    print("MiMo Dev Chat (type 'exit' to quit)\n")
    history = []
    while True:
        try:
            user_input = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nBye!")
            break
        if user_input.lower() in ("exit", "quit", "q"):
            print("Bye!")
            break
        if not user_input:
            continue

        history.append({"role": "user", "content": user_input})
        messages = [{"role": "system", "content": "You are a helpful coding assistant."}] + history

        from mimo_dev.client import _get_config
        import httpx
        cfg = _get_config()
        async with httpx.AsyncClient(timeout=60) as client:
            resp = await client.post(
                f"{cfg['base_url']}/chat/completions",
                json={"model": cfg["model"], "messages": messages, "temperature": 0.3, "max_tokens": 4096},
                headers={"Authorization": f"Bearer {cfg['api_key']}"},
            )
            resp.raise_for_status()
            data = resp.json()
            reply = data["choices"][0]["message"]["content"]

        history.append({"role": "assistant", "content": reply})
        print(f"\nMiMo: {reply}\n")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="mimo-dev",
        description="AI coding assistant powered by Xiaomi MiMo API",
    )
    sub = parser.add_subparsers(dest="command")

    # explain
    p = sub.add_parser("explain", help="Explain code in a file")
    p.add_argument("file", help="Path to the source file")
    p.add_argument("--lang", help="Override language detection")

    # review
    p = sub.add_parser("review", help="Review code for issues")
    p.add_argument("file", help="Path to the source file")
    p.add_argument("--lang", help="Override language detection")

    # refactor
    p = sub.add_parser("refactor", help="Suggest refactoring improvements")
    p.add_argument("file", help="Path to the source file")
    p.add_argument("--lang", help="Override language detection")

    # generate
    p = sub.add_parser("generate", help="Generate code from description")
    p.add_argument("description", help="What code to generate")
    p.add_argument("--lang", default="python", help="Target language (default: python)")

    # translate
    p = sub.add_parser("translate", help="Translate code to another language")
    p.add_argument("file", help="Path to the source file")
    p.add_argument("--to", required=True, help="Target language")
    p.add_argument("--lang", help="Override source language detection")

    # fix
    p = sub.add_parser("fix", help="Fix code errors")
    p.add_argument("file", help="Path to the source file")
    p.add_argument("--error", help="Error message")
    p.add_argument("--lang", help="Override language detection")

    # test
    p = sub.add_parser("test", help="Generate unit tests")
    p.add_argument("file", help="Path to the source file")
    p.add_argument("--lang", help="Override language detection")

    # chat
    sub.add_parser("chat", help="Interactive chat mode")

    return parser


COMMANDS = {
    "explain": cmd_explain,
    "review": cmd_review,
    "refactor": cmd_refactor,
    "generate": cmd_generate,
    "translate": cmd_translate,
    "fix": cmd_fix,
    "test": cmd_test,
    "chat": cmd_chat,
}


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    handler = COMMANDS[args.command]
    try:
        asyncio.run(handler(args))
    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except KeyboardInterrupt:
        print("\nCancelled.")
        sys.exit(0)


if __name__ == "__main__":
    main()
