from sentence_transformers import SentenceTransformer
import numpy as np
import os   # для работы с файловой системой
import io   # для управления потоком ввода-вывода

class EmbGen:
    def __init__(self, model: str):
        self.model = SentenceTransformer(model)
        self.embeddings = None

    def generate(self, file: io.TextIOWrapper):
        text = file.read()
        self.embeddings = self.model.encode(text, convert_to_numpy=True)

        print(f"Эмбеддинги получены. Форма: {self.embeddings.shape}")

    def generate_text(self, text: str):
        self.embeddings = self.model.encode(text, convert_to_numpy=True)


    def save_embs(self, filepath: str):
        np.save(filepath, self.embeddings)


if __name__ == "__main__":
    generator = EmbGen('intfloat/multilingual-e5-large')

    for item in os.listdir("Texts/"):
        print(item.split(".")[0])
        with open("Texts/"+item, "r") as file:
            generator.generate(file)

            generator.save_embs("Embeddings/"+item.split(".")[0]+".npy")