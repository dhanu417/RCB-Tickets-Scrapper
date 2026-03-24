class RCBScraper:
    def __init__(self, base_url):
        self.base_url = base_url

    def fetch_ticket_availability(self):
        import requests
        from bs4 import BeautifulSoup
        import re

        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            response = requests.get(self.base_url, headers=headers, timeout=10)
            if response.status_code != 200:
                raise Exception(f"Failed to load page: Status {response.status_code}")

            soup = BeautifulSoup(response.text, 'html.parser')
            availability = []

            # Look for ticket information in multiple possible locations
            # 1. Check for ticket-availability class
            ticket_elements = soup.find_all(class_=re.compile('ticket|availability|match', re.I))
            
            # 2. Look for text containing "available", "sold out", "rcb", "srh", etc
            text_content = soup.get_text(separator=' ', strip=True)
            
            # Find match information
            matches = re.findall(r'RCB\s+vs\s+\w+|[A-Z]{2,3}\s+vs\s+RCB', text_content, re.I)
            available_info = re.findall(r'(RCB\s+vs\s+\w+|[A-Z]{2,3}\s+vs\s+RCB).{0,100}?(available|sold out|coming soon)', text_content, re.I)
            
            if available_info:
                for match_info in available_info:
                    if isinstance(match_info, tuple):
                        availability.append(f"{match_info[0]} - {match_info[1]}")
                    else:
                        availability.append(str(match_info))
            
            # 3. If no specific match info found, collect all ticket elements
            if not availability:
                for element in ticket_elements:
                    text = element.get_text(strip=True)
                    if text and len(text) > 0:
                        availability.append(text)
            
            # 4. If still nothing, return indication that page was checked
            if not availability:
                availability = ["Page checked - No specific ticket info found"]

            return availability

        except requests.exceptions.RequestException as e:
            raise Exception(f"Network error while fetching tickets: {str(e)}")
        except Exception as e:
            raise Exception(f"Error parsing ticket page: {str(e)}")

    def check_availability(self):
        availability = self.fetch_ticket_availability()
        return availability