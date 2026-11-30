"""Typed BoardGameGeek client for the Crawlora hosted API."""

from .platform import BoardGameGeekClient, AsyncBoardGameGeekClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = BoardGameGeekClient
AsyncClient = AsyncBoardGameGeekClient
__version__ = '0.3.0'
DISPLAY_NAME = 'BoardGameGeek'
PLATFORM = 'boardgamegeek'
CONTRACT_REVISION = 'sha256:eea1a0fe8d8ec5085ce7c7fed91cdab59afc3bf2113f780ff33f2831037ec25c'

__all__ = [
    "BoardGameGeekClient", "AsyncBoardGameGeekClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
