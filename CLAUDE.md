# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

A Python hangman game. Python 3.13, managed with `uv` (see `pyproject.toml`).

## Commands

```bash
# Run the app
uv run python main.py

# Install dependencies (when added)
uv add <package>
```

## Structure

All game logic lives in `main.py`. The project is a single-file script at this stage — `main()` is the entry point.
