"""Restream_Plus control plane.

See `docs/architecture/system-overview.md` for the orientation and
`docs/architecture/README.md` for the ADR index.
"""

from app.version import BUILD_SHA, __version__

__all__ = ["__version__", "BUILD_SHA"]
