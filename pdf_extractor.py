import pdfplumber
from os import listdir

def extract_text_pdfplumber(pdf_filename: str, input_folder: str = "Files", output_folder: str = "Texts"):
    text = ""
    with pdfplumber.open(f"{input_folder}/{pdf_filename}") as pdf:
        for page in pdf.pages:
            text += page.extract_text_simple() or ""

    with open(f"{output_folder}/{pdf_filename.split('.')[:-1]}.txt", "w+") as text_file:
        text_file.write(text)

    return text


if __name__ == "__main__":
    for item in listdir("Files/"):
        extract_text_pdfplumber(item)