class InstagramScraper:
    def __init__(self, username):
        self.username = username
        self.base_url = f"https://www.instagram.com/{username}/"

    def fetch_latest_posts(self):
        import requests
        from bs4 import BeautifulSoup

        response = requests.get(self.base_url)
        if response.status_code != 200:
            raise Exception("Failed to load page")

        soup = BeautifulSoup(response.text, 'html.parser')
        scripts = soup.find_all('script', type='text/javascript')
        for script in scripts:
            if 'window._sharedData =' in script.text:
                json_data = script.text.split(' = ', 1)[1].rstrip(';')
                break
        else:
            raise Exception("Could not find shared data")

        import json
        data = json.loads(json_data)
        posts = data['entry_data']['ProfilePage'][0]['graphql']['user']['edge_owner_to_timeline_media']['edges']
        
        latest_posts = []
        for post in posts:
            post_data = {
                'id': post['node']['id'],
                'shortcode': post['node']['shortcode'],
                'timestamp': post['node']['taken_at_timestamp'],
                'image_url': post['node']['thumbnail_src'],
                'caption': post['node']['edge_media_to_caption']['edges'][0]['node']['text'] if post['node']['edge_media_to_caption']['edges'] else ''
            }
            latest_posts.append(post_data)

        return latest_posts