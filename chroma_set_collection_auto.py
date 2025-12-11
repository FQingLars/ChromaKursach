import os
import chromadb
from chromadb.utils import embedding_functions


client = chromadb.PersistentClient(path="Databases/")

embedding_func = embedding_functions.SentenceTransformerEmbeddingFunction(model_name="intfloat/multilingual-e5-large")
collection = client.get_or_create_collection(name="AutoKursach", embedding_function=embedding_func)

resource = {"filenames": [],
            "doctexts": []}

for file in os.listdir("Files/"):
    filename = os.path.splitext(file)[0]

    with open("Texts/"+filename+".txt", "r") as f:
        doctext = f.read()

        resource['filenames'].append(filename)
        resource['doctexts'].append(doctext)

    print(f"Файл {file} обработан.")

collection.add(ids=resource["filenames"],
               documents=resource["doctexts"])

print("Данные сохранены в коллекцию.")


