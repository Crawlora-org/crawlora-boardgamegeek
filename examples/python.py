import os

from crawlora_boardgamegeek import BoardGameGeekClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with BoardGameGeekClient(api_key=api_key) as client:
    taxonomy = client.taxonomy()
    print('taxonomy', taxonomy)
    game = client.game(id='13')
    print('game', game)
