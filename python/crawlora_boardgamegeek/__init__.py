"""Typed BoardGameGeek client for the Crawlora hosted API."""

from .platform import BoardGameGeekClient, AsyncBoardGameGeekClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = BoardGameGeekClient
AsyncClient = AsyncBoardGameGeekClient
__version__ = '0.2.0'
DISPLAY_NAME = 'BoardGameGeek'
PLATFORM = 'boardgamegeek'
CONTRACT_REVISION = 'sha256:7746753ef6c347c43b9696e40de8db3b0c70f190f7986dc134ed2114fe4b6ac9'

__all__ = [
    "BoardGameGeekClient", "AsyncBoardGameGeekClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
