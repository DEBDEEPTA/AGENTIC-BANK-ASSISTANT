from pathlib import Path
import pandas as pd
import json

RAW_DIR = Path("app/data/raw")

JSON_DIR = Path("app/data/generated_json")

JSON_DIR.mkdir(parents=True,exist_ok=True)


def convert_excel_to_json():

    excel_files = list(RAW_DIR.glob("*.xlsx"))

    for excel_file in excel_files:

        print(f"Processing {excel_file.name}")
        df = pd.read_excel(excel_file)
        records = (df.fillna("").to_dict(orient="records"))

        output_file = (
            JSON_DIR /
            f"{excel_file.stem}.json"
        )

        with open(output_file,"w",encoding="utf-8") as f:

            json.dump(
                records,
                f,
                indent=4,
                ensure_ascii=False
            )

        print(
            f"Generated "
            f"{output_file.name}"
        )


if __name__ == "__main__":
    #DEBUG
    convert_excel_to_json()