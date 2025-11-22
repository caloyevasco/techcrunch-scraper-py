import requests
from bs4 import BeautifulSoup
from schemas.article_schema import TechCrunchHeadlineArticles
import time
import random

home = 'https://techcrunch.com/'

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
    'Accept': 'text/html,application/xhtml+xml',
    'Accept-Language': 'en-US,en;q=0.9',
}

session = requests.Session()
session.headers.update(headers)

def main():

    response = requests.get(home)
    soup = BeautifulSoup(response.text, 'html.parser')
    links = soup.find_all('a', class_='loop-card__title-link')

    links = links[4:]

    print(links)

    # Starts of looping through all the posts on the headlin, collecting the a links' text and href content.
    for index, element in enumerate(links, 0):

        article = TechCrunchHeadlineArticles(
            title=element.get_text(),
            href=element.get('href')
        )
        # with the href scraped from the headlines, now we access the href of the article and scrape that too.
        article_response = requests.get(article.href)
        article_soup = BeautifulSoup(article_response.text, 'html.parser')
        contents = article_soup.find_all('p', class_='wp-block-paragraph')

        # since the article will now have the content of the article, we now scrape the 'p' tags and then concatenate them.
        full_content = "\n".join([content.get_text() for content in contents])


        print(f"Done processing {index}")
        sleep_value = random.uniform(1,3)

        print(f"Sleeping for {sleep_value}s before making another request...")

        time.sleep(sleep_value)



if __name__ == "__main__":
    main()
 