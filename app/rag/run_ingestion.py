from app.rag.excel_to_json import convert_excel_to_json
from app.rag.load_all_collections import  load_all_collections

def run_pipeline():

    print("STEP 1 : Excel → JSON")
    convert_excel_to_json()

    print("STEP 2 : JSON → ChromaDB")
    load_all_collections()

    print("Pipeline Completed")


if __name__ == "__main__":

    run_pipeline()