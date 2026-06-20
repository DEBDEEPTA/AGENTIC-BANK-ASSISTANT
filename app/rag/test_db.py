import chromadb

# Initialize the persistent client pointing to your local database directory
client = chromadb.PersistentClient(path=r"D:\DEBDEEPTA_BACKUP\BANK_AGENT_SYSTEM\chroma_db")




def get_all_collections()->None:
    # Fetch all collections
    collections = client.list_collections()
    # Print the names of the collections
    for col in collections:
        print(f"Collection Name: {col.name}")

def delete_collections(collection_name:str|None=None)-> None:
    # Delete Collection
    try:
        client.delete_collection(name=collection_name)
        print("Collection Deleted Sucessfully")
    except Exception as e:
        print("Error in Delete Operation",e)

    # Fetch all collections
    collections = client.list_collections()
    # Print the names of the collections
    for col in collections:
        print(f"Collection Name: {col.name}")

if __name__=="__main__":
    # DEBUG
    print("hi")

    get_all_collections()
    #delete_collections("fd_rates")