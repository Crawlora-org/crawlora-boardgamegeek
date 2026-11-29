import { BoardGameGeekClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new BoardGameGeekClient({ apiKey });

  const taxonomy = await client.taxonomy({  });
  console.log("taxonomy", taxonomy);
  const game = await client.game({ id: "13" });
  console.log("game", game);
