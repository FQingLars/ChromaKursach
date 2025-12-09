import os
import fitz
import re


def extract_text_smart(pdf_path: str):
    doc = fitz.open(pdf_path)
    full_text = ""

    for page_num, page in enumerate(doc):
        blocks = page.get_text("dict", flags=fitz.TEXT_PRESERVE_LIGATURES | fitz.TEXT_PRESERVE_WHITESPACE)["blocks"]

        text_blocks = []
        for block in blocks:
            if "lines" not in block:
                continue
            x0 = block["bbox"][0]
            y0 = block["bbox"][1]
            text = ""
            for line in block["lines"]:
                line_text = "".join(span["text"] for span in line["spans"])
                text += line_text + "\n"
            if text.strip():
                text_blocks.append({"x0": x0, "y0": y0, "text": text.strip()})

        if not text_blocks:
            continue

        text_blocks.sort(key=lambda b: b["x0"])
        x_positions = [b["x0"] for b in text_blocks]

        page_width = page.rect.width
        gap_threshold = page_width * 0.1

        columns = []
        current_col = [text_blocks[0]]
        for i in range(1, len(text_blocks)):
            prev_x = text_blocks[i - 1]["x0"]
            curr_x = text_blocks[i]["x0"]
            if curr_x - prev_x > gap_threshold:
                columns.append(current_col)
                current_col = [text_blocks[i]]
            else:
                current_col.append(text_blocks[i])
        columns.append(current_col)

        for col in columns:
            col.sort(key=lambda b: b["y0"])

        page_text = ""
        for col in columns:
            for block in col:
                page_text += block["text"] + "\n\n"

        full_text += page_text + "\n"

    doc.close()
    return full_text

def clean_pdf_text(text):
    text = text.replace('\xad', '')
    text = text.replace('­', '')
    text = re.sub(r'\s*-\s*\n\s*', '-', text)

    text = re.sub(r'([а-яА-ЯёЁa-zA-Z0-9])\n([а-яА-ЯёЁa-zA-Z0-9])', r'\1 \2', text)

    text = re.sub(r'\n{3,}', '\n\n', text)
    text = re.sub(r' +', ' ', text)

    return text.strip()

if __name__ == "__main__":
    for item in os.listdir("Files/"):
        res = extract_text_smart("Files/"+item)
        res = clean_pdf_text(res)

        with open("Texts/"+("".join(item.split(".")[:-1]))+".txt", "w+") as f:
            f.write(res)