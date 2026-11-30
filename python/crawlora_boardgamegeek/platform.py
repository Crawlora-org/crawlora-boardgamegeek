"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class BoardGameGeekClient(CrawloraClient):
    """Synchronous BoardGameGeek API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-boardgamegeek-python/0.3.0')
        super().__init__(*args, **kwargs)

    def blog(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boardgamegeek-blog', params, response_type=response_type, timeout=timeout, headers=headers)

    def blogpost(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boardgamegeek-blogpost', params, response_type=response_type, timeout=timeout, headers=headers)

    def blogposts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boardgamegeek-blogposts', params, response_type=response_type, timeout=timeout, headers=headers)

    def blogs(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boardgamegeek-blogs', params, response_type=response_type, timeout=timeout, headers=headers)

    def cardsets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boardgamegeek-cardsets', params, response_type=response_type, timeout=timeout, headers=headers)

    def entity(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boardgamegeek-entity', params, response_type=response_type, timeout=timeout, headers=headers)

    def game(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boardgamegeek-game', params, response_type=response_type, timeout=timeout, headers=headers)

    def geeklist(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boardgamegeek-geeklist', params, response_type=response_type, timeout=timeout, headers=headers)

    def geeklist_items(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boardgamegeek-geeklist-items', params, response_type=response_type, timeout=timeout, headers=headers)

    def geeklists(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boardgamegeek-geeklists', params, response_type=response_type, timeout=timeout, headers=headers)

    def hotness(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boardgamegeek-hotness', params, response_type=response_type, timeout=timeout, headers=headers)

    def links(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boardgamegeek-links', params, response_type=response_type, timeout=timeout, headers=headers)

    def media(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boardgamegeek-media', params, response_type=response_type, timeout=timeout, headers=headers)

    def recommendations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boardgamegeek-recommendations', params, response_type=response_type, timeout=timeout, headers=headers)

    def reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boardgamegeek-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    def taxonomy(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boardgamegeek-taxonomy', params, response_type=response_type, timeout=timeout, headers=headers)

    def thread(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boardgamegeek-thread', params, response_type=response_type, timeout=timeout, headers=headers)

    def threads(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boardgamegeek-threads', params, response_type=response_type, timeout=timeout, headers=headers)

    def user(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boardgamegeek-user', params, response_type=response_type, timeout=timeout, headers=headers)

    def users(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boardgamegeek-users', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncBoardGameGeekClient(AsyncCrawloraClient):
    """Asynchronous BoardGameGeek API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-boardgamegeek-python/0.3.0')
        super().__init__(*args, **kwargs)

    async def blog(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boardgamegeek-blog', params, response_type=response_type, timeout=timeout, headers=headers)

    async def blogpost(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boardgamegeek-blogpost', params, response_type=response_type, timeout=timeout, headers=headers)

    async def blogposts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boardgamegeek-blogposts', params, response_type=response_type, timeout=timeout, headers=headers)

    async def blogs(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boardgamegeek-blogs', params, response_type=response_type, timeout=timeout, headers=headers)

    async def cardsets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boardgamegeek-cardsets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def entity(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boardgamegeek-entity', params, response_type=response_type, timeout=timeout, headers=headers)

    async def game(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boardgamegeek-game', params, response_type=response_type, timeout=timeout, headers=headers)

    async def geeklist(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boardgamegeek-geeklist', params, response_type=response_type, timeout=timeout, headers=headers)

    async def geeklist_items(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boardgamegeek-geeklist-items', params, response_type=response_type, timeout=timeout, headers=headers)

    async def geeklists(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boardgamegeek-geeklists', params, response_type=response_type, timeout=timeout, headers=headers)

    async def hotness(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boardgamegeek-hotness', params, response_type=response_type, timeout=timeout, headers=headers)

    async def links(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boardgamegeek-links', params, response_type=response_type, timeout=timeout, headers=headers)

    async def media(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boardgamegeek-media', params, response_type=response_type, timeout=timeout, headers=headers)

    async def recommendations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boardgamegeek-recommendations', params, response_type=response_type, timeout=timeout, headers=headers)

    async def reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boardgamegeek-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    async def taxonomy(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boardgamegeek-taxonomy', params, response_type=response_type, timeout=timeout, headers=headers)

    async def thread(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boardgamegeek-thread', params, response_type=response_type, timeout=timeout, headers=headers)

    async def threads(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boardgamegeek-threads', params, response_type=response_type, timeout=timeout, headers=headers)

    async def user(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boardgamegeek-user', params, response_type=response_type, timeout=timeout, headers=headers)

    async def users(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boardgamegeek-users', params, response_type=response_type, timeout=timeout, headers=headers)
