"""テキスト挨拶。--json を足す feature 練習用（いまは未実装）。"""

from __future__ import annotations

import argparse
import sys


def greet(name: str) -> str:
    return f"hello, {name}"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Say hello")
    parser.add_argument("name", help="who to greet")
    # TODO(feature): --json で {"message": "..."} を出す。テキスト経路は変えない。
    args = parser.parse_args(argv)
    print(greet(args.name))
    return 0


if __name__ == "__main__":
    sys.exit(main())
