# URL Response Saver

A simple Python script to fetch the response from a given URL and save it to a local file.  
This project is useful for quickly downloading raw response data (HTML, JSON, etc.) from any web page or API.

## Features
- Fetches data from a URL using the `requests` library
- Saves the response content to a local file
- Easy to customize for any URL

Install all dependencies with:
```bash
pip install -r requirements.txt
```

## Usage
1. Clone the repository:
   ```bash
   git clone https://github.com/soroushsohrabi/url-response-saver.git
   cd url-response-saver
   ```

2. Run the script:
   ```bash
   python fetch_response.py
   ```

3. The response will be saved into `adidas.txt` (or any filename you specify).
