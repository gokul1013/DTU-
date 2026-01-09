import os
from google import genai
from config.gemini_config import GEMINI_MODEL

def refine_implementation_plan(raw_plan: str) -> str:
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

    prompt = f"""
You are an IT Change Management expert.
You are an IT Change Management expert and automation engineer.

Refine the following ServiceNow implementation plan into a structured format suitable for automation execution.  

Follow these rules:

1. **Script** entries must include:
   - script_name
   - destination_server
   - destination_database

2. **Stored Procedure (SP)** entries must include:
   - source_server
   - source_database
   - stored_procedure_name
   - destination_server
   - destination_database

3. **SSIS Package** entries must include:
   - source_server
   - source_database
   - ssis_project_name
   - destination_server
   - destination_database

4. **Environmental ID** entries must include:
   - variable_id
   - destination_server
   - destination_database

5. Present the output in a **clear JSON-like structure**.

Implementation Plan:
{raw_plan}
"""

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt
    )

    return response.text
