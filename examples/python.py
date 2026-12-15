import os

from crawlora_levelsfyi import LevelsFyiClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with LevelsFyiClient(api_key=api_key) as client:
    company_search = client.company_search(query='Google')
    print('company_search', company_search)
    job_families = client.job_families()
    print('job_families', job_families)
