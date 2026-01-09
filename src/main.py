from dotenv import load_dotenv
from src.snow_client import get_implementation_plan
from src.gemini_refiner import refine_implementation_plan
from src.file_writer import write_to_file

load_dotenv()

CHANGE_NUMBER = "CHG0030003"

raw_plan = get_implementation_plan(CHANGE_NUMBER)
refined_plan = refine_implementation_plan(raw_plan)
file_path = write_to_file(CHANGE_NUMBER, refined_plan)

print(f"Refined implementation plan saved to {file_path}")
