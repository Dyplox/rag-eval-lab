"""rag-eval-lab: a small RAG system and the evals that keep it honest."""

from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("rag-eval-lab")
except PackageNotFoundError:  # pragma: no cover - only when running from a raw checkout
    __version__ = "0.0.0"

__all__ = ["__version__"]
