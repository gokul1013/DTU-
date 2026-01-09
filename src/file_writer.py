from pathlib import Path

def write_to_file(change_number: str, content: str):
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)

    file_path = output_dir / f"{change_number}_implementation_plan.txt"
    file_path.write_text(content, encoding="utf-8")

    return file_path
