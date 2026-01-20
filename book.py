import requests
from bs4 import BeautifulSoup
import pandas as pd


def scrape_books_clean():
    print("--- Clean Book Scraper v2.1 Starting ---")

    # 依然抓取前 3 页
    main_url_template = "http://books.toscrape.com/catalogue/page-{}.html"

    all_books = []

    for page in range(1, 4):
        url = main_url_template.format(page)
        print(f"Scraping Page {page}...")

        try:
            response = requests.get(url)
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, "html.parser")
                books = soup.find_all("article", class_="product_pod")

                for book in books:
                    title = book.h3.a["title"]

                    # --- 关键修改：去掉价格里的 £ 符号 ---
                    raw_price = book.find("p", class_="price_color").text
                    clean_price = raw_price.replace('£', '')

                    stock = book.find("p", class_="instock availability").text.strip()
                    rating = book.p["class"][1]

                    all_books.append({
                        "Title": title,
                        "Price": clean_price,  # 这里存入的是纯数字字符串
                        "Stock": stock,
                        "Rating": f"{rating} Stars"
                    })
            else:
                print(f"Page {page} failed.")

        except Exception as e:
            print(f"Error: {e}")

    if all_books:
        # 保存
        filename = "clean_books_data.xlsx"
        df = pd.DataFrame(all_books)
        df.to_excel(filename, index=False)
        print(f"\nSUCCESS! Data saved to {filename}")
        print("现在打开 Excel，价格已经是纯数字了！")
    else:
        print("No data found.")


if __name__ == '__main__':
    scrape_books_clean()