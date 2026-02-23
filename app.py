"""Kleine CLI voor begroetingen."""

from __future__ import annotations

import argparse


def make_greeting(name: str) -> str:
    """Geef een Nederlandse begroeting terug."""
    cleaned_name = name.strip() or "vriend"
    return f"Hallo, {cleaned_name}! Welkom bij STAGE_2026."


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Genereer een begroeting.")
    parser.add_argument("--name", default="vriend", help="Naam van de persoon")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    print(make_greeting(args.name))


if __name__ == "__main__":
    main()
