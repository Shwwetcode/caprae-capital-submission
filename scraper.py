# In scraper.py

import requests
from bs4 import BeautifulSoup
import time
from ai_analyzer import get_active_model, analyze_company_text
import json
import os
from dotenv import load_dotenv

def get_urls_from_file(filename="companies.txt"):
    try:
        with open(filename, 'r') as f:
            urls = [line.strip() for line in f if line.strip()]
        return urls
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
        return []

def scrape_text_from_url(url):
    try:
        print(f"Scraping: {url}")
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/54.0.2840.99 Safari/537.36'}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.content, 'html.parser')
        paragraphs = soup.find_all('p')
        content = ' '.join(p.get_text(strip=True) for p in paragraphs)
        print(f"  -> Success: Scraped {len(content)} characters.")
        return content
    except requests.exceptions.RequestException as e:
        print(f"  -> Failed to scrape {url}: {e}")
        return None

if __name__ == "__main__":
    load_dotenv()
    MY_API_KEY = os.getenv("GROQ_API_KEY")

    if not MY_API_KEY:
        print("ERROR: API key not found in .env file.")
    else:
        active_model_name = get_active_model(MY_API_KEY)
        
        if active_model_name:
            company_urls = get_urls_from_file()
            all_results = []

            if company_urls:
                print(f"Found {len(company_urls)} URLs. Starting full process...")
                
                for url in company_urls:
                    scraped_content = scrape_text_from_url(url)
                    
                    if scraped_content:
                        # --- THIS IS THE CORRECTED LINE ---
                        # Added the missing 'active_model_name' argument
                        ai_result = analyze_company_text(MY_API_KEY, active_model_name, url, scraped_content)
                        if ai_result:
                            all_results.append(ai_result)
                    time.sleep(1)

                print("\n\n--- AI Analysis Complete ---")
                print(json.dumps(all_results, indent=2))