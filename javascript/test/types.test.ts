import { BoardGameGeekClient } from "../src/index.js";

const client = new BoardGameGeekClient({ apiKey: "test-key" });
void client.blog({"id": "sample"});
void client.request("boardgamegeek-blog", {"id": "sample"});
const streamResponse: Promise<Response> = client.request("boardgamegeek-blog", {"id": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("boardgamegeek-blog", {"id": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.blog({"id": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("boardgamegeek-blog", {"id": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("boardgamegeek-blog", {"id": "sample"}, { responseType: "text" });
void rawText;


void client.blogposts();
void client.request("boardgamegeek-blogposts");
// @ts-expect-error The selected operation requires its documented params.
void client.blog();
