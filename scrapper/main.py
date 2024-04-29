import os
import asyncio
import json
from os import getcwd
from os.path import join
from fastapi import FastAPI, File, UploadFile, Response, Path
from async_scrapper import start_scrap
from async_scrapper import stop_scrap
import uvicorn
from typing import Annotated

app = FastAPI()


@app.get("/scrapper/start")
def start_scrapper_path(n: int, cat: int):
    current_directory = getcwd()
    path = join(current_directory, "scrapped_img")
    path = path + '/'
    if not os.path.exists(os.path.join(current_directory, 'processed_urls.json')):
        with open(os.path.join(current_directory, 'processed_urls.json'), 'w') as f:
            json.dump([], f)  # Создание пустого файла JSON
    if not os.path.exists(path):
        os.makedirs(path)
    json_path = join(current_directory, "processed_urls.json")
    asyncio.run(start_scrap(n, cat, path, json_path))
    return {"message": "Scraping completed successfully"}


@app.get("/scrapper/stop")
def stop_scrapper_path():
    asyncio.run(stop_scrap())
    return {"message": "Scraping stopped successfully"}


@app.get("/hello")
def read_root():
    return {"Hello": "scrapper"}