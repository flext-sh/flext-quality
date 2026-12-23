# AUTO-GENERATED FILE — Regenerate with: make check
"""Source-derived structural model contracts.

Copyright (c) 2026 FLEXT Team. All rights reserved.
src/flext_quality/_protocols/arguments
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from collections.abc import Sequence
from typing import TYPE_CHECKING, Protocol, runtime_checkable

from flext_web import FlextWebProtocols

if TYPE_CHECKING:
    from flext_quality import c, t


class FlextQualityProtocolsArguments:
    """Own the structural contracts declared by its model source."""

    @runtime_checkable
    class ArgumentOptionSpec(FlextWebProtocols.BaseModel, Protocol):
        """Structural data contract projected from the owning model."""

        flags: Sequence[str]
        help: str
        action: c.Quality.ArgumentAction | None
        default: t.JsonValue | None
        value_type: c.Quality.ArgumentValueType | None
        nargs: int | str | None
        choices: Sequence[str] | None
        dest: str | None

    @runtime_checkable
    class ArgumentParserSpec(FlextWebProtocols.BaseModel, Protocol):
        """Structural data contract projected from the owning model."""

        description: str

        @property
        def options(
            self,
        ) -> Sequence[FlextQualityProtocolsArguments.ArgumentOptionSpec]:
            """Option specifications registered on the command-line parser."""
            ...


__all__: list[str] = [
    "FlextQualityProtocolsArguments",
]
