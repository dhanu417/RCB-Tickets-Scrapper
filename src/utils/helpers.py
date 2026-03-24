def format_date(date):
    return date.strftime("%Y-%m-%d %H:%M:%S")

def handle_http_request(url):
    import requests
    response = requests.get(url)
    response.raise_for_status()
    return response.text

def extract_data_from_html(html, selector):
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(html, 'html.parser')
    return soup.select(selector)