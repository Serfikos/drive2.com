import requests
from bs4 import BeautifulSoup
import time
from load_django import setup_django
setup_django()
from parser_app.models import Post
BASE_URL = "https://www.drive2.com"
START_URL = "https://www.drive2.com/experience/audi/m37/"
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
    'Accept-Language': 'ru-RU,ru;q=0.9,en-US;q=0.8,en;q=0.7'
}

def scrape_drive2_posts():
    
    current_url = START_URL
    page_num = 1
    
    while current_url:
        print(f"Processing page {page_num}: {current_url}")
        
        try:
            response = requests.get(current_url, headers=HEADERS, timeout=20)
            response.raise_for_status() 
            soup = BeautifulSoup(response.text, 'html.parser')

            posts_blocks = soup.find_all('div', class_='c-block')

            if not posts_blocks:
                print("Posts not found on this page. Finishing.")
                break

            new_posts_found_on_page = 0
            for block in posts_blocks:
           
                post_title_tag = block.find('a', attrs={'data-ym-target': 'post_title'})
     
                if not post_title_tag or not post_title_tag.has_attr('href'):
                    continue

                post_url = BASE_URL + post_title_tag['href']
                post_title = ' '.join(post_title_tag.text.split()) 

                obj, created = Post.objects.get_or_create(
                    url=post_url,
                    defaults={'title': post_title}
                )

                if created:
                    new_posts_found_on_page += 1
            
            print(f"Found {new_posts_found_on_page} new posts on this page.")

            next_page_tag = soup.find('a', class_='c-pager__link', rel='next')
            if next_page_tag and next_page_tag.has_attr('href'):
                current_url = BASE_URL + next_page_tag['href']
                page_num += 1
                time.sleep(1.5) 
            else:
                print("\nReached the last page. Ending the loop.")
                current_url = None 

        except requests.RequestException as e:
            print(f"Error requesting page: {e}")
            break
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            break

    print("\nScraping process completed.")

if __name__ == "__main__":
    scrape_drive2_posts()