import chromadb
import numpy as np
from pdf_extractor import *
from embeddings_generator import EmbGen


def add_data(path_to_pdf_file: str):
    text = extract_text_smart(path_to_pdf_file)
    text = clean_pdf_text(text)

    filename = path_to_pdf_file.split('/')[-1]
    filename = "".join(filename.split(".")[:-1])

    with open("Texts/" + filename + ".txt", "w+") as file:
        file.write(text)

    generator = EmbGen('all-MiniLM-L6-v2')

    with open("Texts/" + filename + ".txt", "r") as file:
        generator.generate(file)
        generator.save_embs("Embeddings/" + filename + ".npy")

    embedding = np.load("Embeddings/" + filename + ".npy")
    embedding = embedding.reshape(-1)

    if embedding.size == 0:
        print(f"Пропущен {filename}: пустой эмбеддинг")
        return

    print(f"Файл {filename}.pdf обработан, форма эмбеддинга: {embedding.shape}")

    client = chromadb.PersistentClient(path="Databases/")
    collection = client.get_collection("Krutoy_Kursach")

    collection.add(ids=filename,
                   documents=text,
                   embeddings=embedding)

    print("Данные сохранены в коллекцию.")


def query_data(query: str, results: int = 2):
    client = chromadb.PersistentClient(path="Databases/")
    collection = client.get_collection("Krutoy_Kursach")

    result = collection.query(query_texts=query, n_results=results)

    return result


if __name__ == "__main__":
    result = query_data("The Bible and the spiritual space of Russian word")