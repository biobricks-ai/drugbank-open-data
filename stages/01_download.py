import requests
import re
import os
import zipfile
from urllib.parse import urljoin

def download_data():
    base_url = "https://go.drugbank.com/releases/latest"
    print(f"Fetching {base_url}...")
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }
    
    response = requests.get(base_url, headers=headers)
    response.raise_for_status()
    
    match = re.search(r'href="(/releases/[^"]+/downloads/all-drugbank-vocabulary)"', response.text)
    
    if not match:
        print("Could not find vocabulary download link on page.")
        match = re.search(r'href="(/releases/[^"]+/downloads/[^"]*vocabulary[^"]*)"', response.text, re.IGNORECASE)
        if not match:
            print("Page content snippet:")
            print(response.text[:1000])
            exit(1)
            
    rel_url = match.group(1)
    download_url = urljoin("https://go.drugbank.com", rel_url)
    
    print(f"Found download URL: {download_url}")
    
    # Ensure download directory exists
    os.makedirs("download", exist_ok=True)
    
    local_zip = "download/vocabulary.zip"
    
    with requests.get(download_url, headers=headers, stream=True) as r:
        r.raise_for_status()
        with open(local_zip, 'wb') as f:
            for chunk in r.iter_content(chunk_size=8192):
                f.write(chunk)
                
    print(f"Downloaded to {local_zip}")
    
    with zipfile.ZipFile(local_zip, 'r') as zip_ref:
        zip_ref.extractall("download")
        
    print("Unzipped contents:")
    for f in os.listdir("download"):
        print(f)

if __name__ == "__main__":
    download_data()
