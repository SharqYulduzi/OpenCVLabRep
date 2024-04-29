import asyncio
from bs4 import BeautifulSoup
import requests
import urllib
import json
import httpx
cancel_event = asyncio.Event()


async def category_check(cat):
    match cat:
        case 0:
            return "elektrogitary"
        case 1:
            return "akusticheskie-gitary"
        case 2:
            return "czifrovye-pianino"


async def scrap_page(link, root, processed_urls, json_path, path):
    if cancel_event.is_set():
        return
    if link not in processed_urls:
        try:
            result = requests.get(f'{root}{link}')
            content = result.text  # get the html
            soup = BeautifulSoup(content, "lxml")  # give the html to soup
            processed_urls.append(link)  # Добавление нового URL в список
            # Сохранение обновленного списка обработанных URL-адресов в JSON-файл
            with open(json_path, 'w') as f:
                json.dump(list(processed_urls), f)
            # get all the anchor links with the custom class
            # the element or the class name will change based on your case
            imgs = soup.find("img", id="slide1")
            if imgs is not None:
                imgUrl = imgs['data-src']
                title = imgs['alt'].replace('/', '')

                with urllib.request.urlopen(imgUrl) as url:
                    image_path = path + f'{title}.jpg'
                    output = open(image_path, "wb")
                    output.write(url.read())
                    output.close()
        except httpx.HTTPError as exc:
            print(f"scrap_images: HTTP Error {exc}")
        except Exception as exc:
            print(f"parse_category_images: Error {exc}")


async def start_scrap(n, cat, path, json_path):
    cancel_event.clear()
    # Загрузка ранее обработанных URL-адресов из JSON-файла
    try:
        with open(json_path, 'r') as f:
            processed_urls = json.load(f)
    except FileNotFoundError:
        processed_urls = set()
    category = await category_check(cat)
    i = 1
    counter = 0
    page = requests.get(f'https://www.muztorg.ru/category/{category}?page={i}')
    time_to_sleep_when_captcha = 5
    root = 'https://www.muztorg.ru'
    try:
        while (page.status_code == 200):
            if cancel_event.is_set():
                return
            if counter == n:
                break
            content = page.text
            soup = BeautifulSoup(content, "lxml")
            allfd = soup.find_all('section', class_="product-thumbnail")
            links = []
            for href in allfd:
                try:
                    prod_url = href.find('a', href=True)['href']
                    if ('/product' in prod_url):
                        links.append(prod_url)
                except:
                    await asyncio.sleep(time_to_sleep_when_captcha)
                    time_to_sleep_when_captcha = 1
            tasks = []
            for link in links:
                if counter != n and link not in processed_urls:
                    counter += 1
                    tasks.append(scrap_page(link, root, processed_urls, json_path, path))
                else:
                    break
            await asyncio.gather(*tasks)
            i += 1
            page = requests.get(f'https://www.muztorg.ru/category/{category}?page={i}')
    except httpx.HTTPError as exc:
        print(f"parse_category_images: HTTP Error {exc}")
    except Exception as exc:
        print(f"parse_category_images: Error {exc}")


async def stop_scrap():
    cancel_event.set()
