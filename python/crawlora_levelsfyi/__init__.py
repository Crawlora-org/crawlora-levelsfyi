"""Typed Levels.fyi client for the Crawlora hosted API."""

from .platform import LevelsFyiClient, AsyncLevelsFyiClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = LevelsFyiClient
AsyncClient = AsyncLevelsFyiClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Levels.fyi'
PLATFORM = 'levelsfyi'
CONTRACT_REVISION = 'sha256:40759ab1ee2438ca2aabdbabc0f14596a1e4f25794220340135ae42130f1ab87'

__all__ = [
    "LevelsFyiClient", "AsyncLevelsFyiClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
