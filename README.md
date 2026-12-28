# Agent Engineer Roadmap

Agent Engineer Learning and Engineering Practice.

本项目用于系统化学习和实践 Agent 工程开发，覆盖 Python 工程基础、LLM 应用、Tool Calling、RAG、Agent、自动化评估和企业级交付。

## 技术基线

- Operating Systems: Windows 11 / Linux / macOS
- Python: 3.12
- Dependency Manager: uv
- Package Management: pyproject.toml + uv.lock
- Testing: pytest
- Linting: Ruff
- Type Checking: mypy

## Environment Setup

Install Python 3.12 and uv first.

进入项目目录：

    cd D:\WKK\Agent\agent-engineer-roadmap

同步项目依赖：

    uv sync --extra dev

运行测试：

    uv run pytest

代码检查：

    uv run ruff check .

代码格式检查：

    uv run ruff format --check .

## Project Structure

- docs/: Architecture, roadmap, standards and learning notes
- examples/: Engineering examples
- projects/: Practical engineering projects
- reports/: Acceptance and weekly reports
- scripts/: Automation scripts
- src/agent_engineer/: Main Python package
- tests/: Unit, integration, security and evaluation tests

## Cross-platform Policy

The project targets Windows 11, Linux and macOS.

- Use uv for dependency management.
- Commit uv.lock.
- Do not commit .venv.
- Use UTF-8 encoding.
- Use pathlib for cross-platform file paths.
- Avoid hard-coded operating-system-specific paths.