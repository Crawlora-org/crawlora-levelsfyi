import { LevelsFyiClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new LevelsFyiClient({ apiKey });

  const companySearch = await client.companySearch({ query: "Google" });
  console.log("companySearch", companySearch);
  const jobFamilies = await client.jobFamilies({  });
  console.log("jobFamilies", jobFamilies);
