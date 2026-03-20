import os
import json
import requests
from bs4 import BeautifulSoup
import urllib3
import re

# Disable SSL warnings
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def split_into_sentences(text):
    """
    Splits the text into individual sentences based on periods that end sentences.
    """
    text_with_spaces = text.replace("\n", " ")

    # Define abbreviations and patterns to avoid splitting
    abbreviations = ["Inc", "Ltd", "Dr", "Mr", "Mrs", "Ms", "Jr", "Sr", "Co", "e.g", "i.e"]
    abbreviation_pattern = r'\b(?:' + '|'.join(re.escape(abbrev) for abbrev in abbreviations) + r')\.'

    # Temporarily replace periods in abbreviations with a placeholder
    placeholder = "<<<PERIOD>>>"
    text_with_placeholders = re.sub(abbreviation_pattern, lambda m: m.group(0).replace(".", placeholder), text_with_spaces)

    # Temporarily replace periods in numbers or dates with a placeholder
    text_with_placeholders = re.sub(r'(?<=\d)\.(?=\d)', placeholder, text_with_placeholders)

    # Split sentences using a regex that matches periods followed by spaces and uppercase letters
    sentences = re.split(r'\.\s+(?=[A-Z])', text_with_placeholders)

    # Restore the placeholders back to periods
    sentences = [sentence.replace(placeholder, ".").strip() for sentence in sentences if sentence.strip()]

    return sentences

def scrape_and_save(url, filename, cookies=None):
    headers = {
        "User-Agent": "Mozilla/5.0"
    }
    
    # Send a GET request with cookies
    response = requests.get(url, cookies=cookies, headers=headers, verify=False)
    response.raise_for_status()  # Raise an error for bad responses (4xx or 5xx)

    # Parse the HTML content using BeautifulSoup
    soup = BeautifulSoup(response.text, "html.parser")

    # Extract the title and all text content from the page
    title = soup.title.string if soup.title else "No Title"
    text = soup.get_text(separator="\n").strip()

    # Split the text into individual sentences
    sentences = split_into_sentences(text)

    # Prepare the result
    result = {
        "url": url,
        "title": title,
        "sentences": sentences,  # Save all sentences
    }

    # Save the result to a file
    filepath = os.path.join("web_info", filename)
    os.makedirs(os.path.dirname(filepath), exist_ok=True)  # Ensure the directory exists
    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(result, file, ensure_ascii=False, indent=4)

def main():
    cookies = {
        "enwikimwuser-sessionId": "be99ee98f27d7c06d806",
        "GerlP": "US:VA:Ashburn:39.05:-77.49:v4",
        "NetworkProbeLimit": "0.001",
        "scrly_log_1": "1",
        "scrly_log_1829376263": "1",
        "scrly_log_3985050910": "1",
        "scrly_token": "MzBlY2E2N2Y6bnNlZTU2MEBsc3I3Lm5ldDp1c2VyaW1wb3J0QGxzcjcubmV0OmxzcjduZXRTdHVkZW50c0hpZ2hTY2hvb2xMU05IU0dyYWRlMTFTVEE6LTo6b3U6MzowOjo6MDow",
        "WMF-DP": "4f8",
        "WMF-Last-Access": "07-May-2025",
        "WMF-Last-Access-Global": "07-May-2025",
    }

    # List of tasks (URLs and filenames)
    tasks = [
        ("https://en.wikipedia.org/wiki/My_Little_Pony:_Friendship_Is_Magic", "friendship_is_magic.json"),
    ]

    # Scrape and save each task
    for url, filename in tasks:
        scrape_and_save(url, filename, cookies=cookies)

if __name__ == "__main__":
    main()
