import requests
from bs4 import BeautifulSoup

# Target website for scraping
URL = 'https://www.bbc.com/news'  # Example: BBC News

# Define custom headers to mimic a browser
headers = {
    'User-Agent': 'Mozilla/5.0'
}

try:
    # Send GET request
    response = requests.get(URL, headers=headers)

    # Check if the request was successful
    if response.status_code == 200:
        soup = BeautifulSoup(response.content, 'html.parser')

        # Find all headline tags - adjust as per target site
        headlines = soup.find_all('h2')  # or 'h3', 'title', etc.

        # Extract text and clean headlines
        cleaned_headlines = [headline.text.strip() for headline in headlines if headline.text.strip() != '']

        # Save to .txt file
        with open('headlines.txt', 'w', encoding='utf-8') as f:
            for line in cleaned_headlines:
                f.write(line + '\n')

        print(f"[✓] {len(cleaned_headlines)} headlines saved to 'headlines.txt'.")

    else:
        print(f"[✗] Failed to retrieve data. Status code: {response.status_code}")

except Exception as e:
    print(f"[✗] Error occurred: {e}")
