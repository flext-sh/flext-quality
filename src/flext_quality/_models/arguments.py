"""Command argument models for flext-quality.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from collections.abc import Sequence

from flext_web import m

from flext_quality import c, t


class FlextQualityModelsArguments:
    """Own the command argument models of ``m.Quality``."""

    class ArgumentOptionSpec(m.ManagedModel):
        """Typed argparse option spec for quality tooling."""

        flags: Sequence[str] = m.Field(
            description=(
                "Command-line flag strings for this option (e.g. '-v', '--verbose')."
            ),
        )
        help: str = m.Field(
            description=(
                "Help text describing the option, shown in command-line usage output."
            ),
        )
        action: c.Quality.ArgumentAction | None = m.Field(
            default=None,
            description=(
                "Argparse action to perform when the option is provided (e.g. "
                "store_true)."
            ),
        )
        default: t.JsonValue | None = m.Field(
            default=None,
            description=("Default value used for the option when it is not provided."),
        )
        value_type: c.Quality.ArgumentValueType | None = m.Field(
            default=None,
            description=(
                "Type the option's value is converted to (e.g. string, integer, "
                "boolean)."
            ),
        )
        nargs: int | str | None = m.Field(
            default=None,
            description=(
                "Number of command-line arguments this option consumes, per "
                "argparse nargs semantics."
            ),
        )
        choices: Sequence[str] | None = m.Field(
            default=None,
            description=(
                "Restricted set of values the option accepts; None means any "
                "value is accepted."
            ),
        )
        dest: str | None = m.Field(
            default=None,
            description=(
                "Name of the attribute the parsed option value is stored under; "
                "None derives it from the flags."
            ),
        )

    class ArgumentParserSpec(m.ManagedModel):
        """Typed parser spec consumed by canonical quality utilities."""

        description: str = m.Field(
            description=(
                "Human-readable description of the command-line parser's purpose."
            ),
        )
        options: Sequence[FlextQualityModelsArguments.ArgumentOptionSpec] = m.Field(
            description=(
                "Option specifications registered on the command-line parser."
            ),
        )


__all__: list[str] = ["FlextQualityModelsArguments"]
