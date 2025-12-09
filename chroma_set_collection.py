import os
import chromadb
import numpy as np


client = chromadb.PersistentClient(path="Databases/")

collection = client.get_or_create_collection(name="Krutoy_Kursach")

resource = {"filenames": [],
            "doctexts": [],
            "embeddings": []}

for file in os.listdir("Files/"):
    filename = os.path.splitext(file)[0]

    with open("Texts/"+filename+".txt", "r") as f:
        doctext = f.read()

    embedding = np.load("Embeddings/" + filename + ".npy")
    embedding = embedding.reshape(-1)

    if embedding.size == 0:
        print(f"Пропущен {filename}: пустой эмбеддинг")
        continue

    if embedding.size > 0:
        resource['filenames'].append(filename)
        resource['doctexts'].append(doctext)
        resource['embeddings'].append(embedding.tolist())

    print(f"Файл {file} обработан, форма эмбеддинга: {embedding.shape}")

collection.add(ids=resource["filenames"],
               documents=resource["doctexts"],
               embeddings=resource["embeddings"])

print("Данные сохранены в коллекцию.")


