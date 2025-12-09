import requests
from bs4 import BeautifulSoup


def get_booklist() -> tuple:
    site_list = tuple(f"https://rep.vsu.by/handle/123456789/46153?offset={n}" for n in range(0, 107, 20))
    publication_links = []

    for item in site_list:
        res = requests.get(item)

        soup = BeautifulSoup(res.text, "html.parser")

        for td in soup.find_all('td', {'headers': 't2'}):
            a_tag = td.find('a')
            if a_tag and a_tag.get('href'):
                publication_links.append(a_tag['href'])

    publication_links = tuple(f"https://rep.vsu.by{i}" for i in publication_links)

    return publication_links

def get_files(url: str, folder: str = "Files"):
    res = requests.get(url)
    soup = BeautifulSoup(res.text, "html.parser")

    title_elem = soup.find('td', class_='metadataFieldValue dc_title')
    title = title_elem.get_text(strip=True) if title_elem else "Без заголовка"

    pdf_link = None
    for a in soup.find_all('a', href=True):
        if '/bitstream/' in a['href']:
            pdf_link = a['href']
            break

    if pdf_link:
        pdf_link = "https://rep.vsu.by/"+pdf_link
        title = title.replace(" ", "_")
        title = title.replace(".", "")

        pdf_resp = requests.get(pdf_link)
        try:
            with open(f"{folder}/{title}.pdf", "wb") as f:
                f.write(pdf_resp.content)
        except OSError as e:
            with open(f"{folder}/{title[:35]}.pdf", "wb") as f:
                f.write(pdf_resp.content)

        return title, pdf_link


if __name__ == "__main__":
    publinks = get_booklist()

    for publink in publinks:
        get_files(publink)