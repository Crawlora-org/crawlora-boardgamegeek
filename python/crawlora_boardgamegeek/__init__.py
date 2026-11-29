"""Typed BoardGameGeek client for the Crawlora hosted API."""

from .platform import BoardGameGeekClient, AsyncBoardGameGeekClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = BoardGameGeekClient
AsyncClient = AsyncBoardGameGeekClient
__version__ = '0.1.0'
DISPLAY_NAME = 'BoardGameGeek'
PLATFORM = 'boardgamegeek'
CONTRACT_REVISION = 'sha256:1bd4a5a5016d82f4e03982650091822d9fd32cb21ffb925df507fba88b609922'

__all__ = [
    "BoardGameGeekClient", "AsyncBoardGameGeekClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
