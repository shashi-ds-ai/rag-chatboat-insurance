# import chromadb

# # Create a persistent ChromaDB client
# client = chromadb.PersistentClient(
#     path="./chroma_db"
# )
# # Step 2: Create collection
# collection = client.get_or_create_collection(
#     name="my_text_collection"
# )
from pathlib import Path

# Get the directory where main.py is located
BASE_DIR = Path(__file__).resolve().parent

# Locate sample.txt in the same folder
file_path = BASE_DIR / "sample.txt"

# Read the file
with open(file_path, "r", encoding="utf-8") as file:
    text_data = file.read()
print(BASE_DIR)
print(text_data)

# collection.add(
#     documents=[text_data],
#     ids=["text_file_1"],
#     metadatas=[
#         {"source": "sample.txt"}
#     ]
# )

# print("Total documents:", collection.count())

# result = collection.get(
#     ids=["text_file_1"]
# )

# print(result["documents"])
# print(result["metadatas"])