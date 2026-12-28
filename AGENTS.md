# AGENTS.md — flext-quality

Law: `~/.agents/rules/law.md`. Workspace contract: the branch-matched
[FLEXT root](https://github.com/flext-sh/flext/blob/0.12.0-dev/AGENTS.md)
(`../AGENTS.md` inside the workspace). This file holds only this package's facts.

**Package:** `flext_quality` · deps: `flext-api`, `flext-cli`, `flext-core`, `flext-web`

## Overview

Unified orchestration platform for Claude Code / agent tooling and quality workflows.
Code generation and project checks consume `flext-infra` as a development tool.

## Structure

```text
src/flext_quality/
├── api.py cli.py __main__.py   # FlextQuality facade + command surface (Check / Validate)
├── mcp/                        # MCP tools (search_code, execute_hook)
├── hooks/                      # hook manager (register / configure / execute)
├── integrations/               # external tool integrations
├── rules/                      # quality rules
├── docs/                       # tools, scripts, core docs
├── services/
└── constants.py typings.py protocols.py models.py utilities.py   # AUTO-GENERATED facets
```

## Code Map

| Symbol                    | Kind  | Location           | Role                                 |
| ------------------------- | ----- | ------------------ | ------------------------------------ |
| `FlextQuality`            | class | `api.py`           | facade: `execute_hook`, `load_rules` |
| `FlextQualityMcpTools`    | class | `mcp/tools.py`     | `search_code`, `execute_hook`        |
| `FlextQualityHookManager` | class | `hooks/manager.py` | hook registration/config/execution   |

## Conventions (specific to this package)

- MCP tools and hook execution are first-class orchestration paths.
- CLI `Check` / `Validate` assemble Ruff, Pyrefly, Bandit, pytest, and coverage
  commands.
- `FlextQualityCodeExecutionBridge.build_typecheck_command` owns type-check command
  construction. It returns Pyrefly argv for the resolved target, requests JSON and
  warning-or-higher diagnostics, and suppresses the progress summary. `Check` and
  `Validate` build command sequences; they do not execute checker subprocesses.
- The checker output follows Pyrefly's native `errors` JSON array. External consumers
  of BasedPyright's `generalDiagnostics` must migrate their parser to that contract.
- `build_basedpyright_command` and the `basedpyright` runtime label are deprecated
  entry points that warn and delegate to Pyrefly. The runtime alias preserves
  arguments verbatim; consumers must migrate checker-specific flags to Pyrefly.
  All maintained callers use
  `build_typecheck_command` and `pyrefly`. Remove both deprecated entry points no
  later than one week after this change is integrated, under the parent signature
  migration policy; this deadline does not remove them automatically.
- Config/settings canonical pattern: ADR-005 (SSOT) and ADR-024 (DI config contract).
- Codemod governance (ast-grep + make mod): ADR-014.

## Commands

Run from the workspace root (selector-free; the root dispatcher routes to every
member — `PROJECT=` is not a root Make variable):

```bash
make check
make tests
```
