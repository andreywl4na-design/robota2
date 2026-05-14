import requests
from bs4 import BeautifulSoup

# URL сайту
url = "http://books.toscrape.com/catalogue/page-1.html"

book_titles = []

# Проходимо по всіх сторінках
while url:
    print(f"Завантаження: {url}")

    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    # Знаходимо всі книги
    books = soup.find_all("article", class_="product_pod")

    # Витягуємо назви книг
    for book in books:
        title = book.h3.a["title"]
        book_titles.append(title)

    # Шукаємо кнопку Next
    next_button = soup.find("li", class_="next")

    if next_button:
        next_page = next_button.a["href"]

        # Формуємо нове посилання
        if "catalogue" not in url:
            url = "http://books.toscrape.com/catalogue/" + next_page
        else:
            base = url.rsplit("/", 1)[0]
            url = base + "/" + next_page
    else:
        url = None

# Виводимо всі назви книг
print("\nСписок усіх книг:\n")

for i, title in enumerate(book_titles, start=1):
    print(f"{i}. {title}")

print(f"\nЗнайдено книг: {len(book_titles)}")