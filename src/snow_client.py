import requests
import os
from config.snow_config import SNOW_URL, SNOW_TABLE

def get_implementation_plan(change_number: str) -> str:
    url = f"{SNOW_URL}/api/now/table/{SNOW_TABLE}"
    params = {
        "sysparm_query": f"number={change_number}",
        "sysparm_fields": "implementation_plan"
    }

    response = requests.get(
        url,
        auth=(os.getenv("SNOW_USERNAME"), os.getenv("SNOW_PASSWORD")),
        params=params
    )
    response.raise_for_status()

    return response.json()["result"][0]["implementation_plan"]
