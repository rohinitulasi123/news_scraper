import requests
from bs4 import BeautifulSoup

url = "https://www.bbc.com/news"
headers = {'User-Agent': 'Mozilla/5.0'}

try:
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, 'html.parser')

    headlines = soup.find_all('h3')

    with open('headlines.txt', 'w', encoding='utf-8') as file:
        for headline in headlines:
            text = headline.get_text(strip=True)
            if text:
                file.write(text + '\n')

    print("✅ Headlines saved to headlines.txt")

except Exception as e:
    print("❌ Failed to write to file:", e)
    