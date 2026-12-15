import { LevelsFyiClient } from "../src/index.js";

const client = new LevelsFyiClient({ apiKey: "test-key" });
void client.cities({"query": "sample"});
void client.request("levelsfyi-cities", {"query": "sample"});
const streamResponse: Promise<Response> = client.request("levelsfyi-cities", {"query": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("levelsfyi-cities", {"query": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.cities({"query": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("levelsfyi-cities", {"query": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("levelsfyi-cities", {"query": "sample"}, { responseType: "text" });
void rawText;


void client.communities();
void client.request("levelsfyi-communities");
// @ts-expect-error The selected operation requires its documented params.
void client.cities();
