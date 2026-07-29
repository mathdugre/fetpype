"""Fetpype's public package interface."""

from importlib.metadata import PackageNotFoundError, version

from .definitions import (
    VALID_RECONSTRUCTION,
    VALID_SEGMENTATION,
    VALID_SURFACE,
    VALID_PREPRO_TAGS,
    VALID_RECON_TAGS,
    VALID_SEG_TAGS,
    VALID_SURF_TAGS,
)

try:
    __version__ = version("fetpype")
except PackageNotFoundError:
    __version__ = "unknown"

__all__ = [
    "VALID_PREPRO_TAGS",
    "VALID_RECONSTRUCTION",
    "VALID_RECON_TAGS",
    "VALID_SEGMENTATION",
    "VALID_SEG_TAGS",
    "VALID_SURFACE",
    "VALID_SURF_TAGS",
    "__version__",
]
