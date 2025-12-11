import chromadb
from pdf_extractor import *
from chromadb.utils import embedding_functions


def add_data(path_to_pdf_file: str):
    text = extract_text_smart(path_to_pdf_file)
    text = clean_pdf_text(text)

    filename = path_to_pdf_file.split('/')[-1]
    filename = "".join(filename.split(".")[:-1])

    with open("Texts/" + filename + ".txt", "w+") as file:
        file.write(text)

    print(f"Файл {filename}.pdf обработан.")

    client = chromadb.PersistentClient(path="Databases/")
    embedding_func = embedding_functions.SentenceTransformerEmbeddingFunction(model_name="intfloat/multilingual-e5-large")
    collection = client.get_collection("AutoKursach", embedding_function=embedding_func)

    collection.add(ids=filename,
                   documents=text)

    print("Данные сохранены в коллекцию.")


def query_data(query: str, results: int = 2):
    client = chromadb.PersistentClient(path="Databases/")
    embedding_func = embedding_functions.SentenceTransformerEmbeddingFunction(model_name="intfloat/multilingual-e5-large")
    collection = client.get_collection("AutoKursach", embedding_function=embedding_func)

    result = collection.query(query_texts=query, n_results=results)

    return result


if __name__ == "__main__":
    result = query_data("Russian word")
    print(result["ids"])