import os
import asyncio
import json
from os import getcwd
from os.path import join
from fastapi import FastAPI, File, UploadFile, Response, Path
from remove_bg import remove_bg
import uvicorn


app = FastAPI()


@app.get("/remover/start")
def start_scrapper_path(n: int, cat: int):
    current_directory = getcwd()
    images_folder = join(current_directory, "img_bg")
    output_folder = join(current_directory, "output")
    remove_bg(images_folder, output_folder)
    return {"message": "Removing completed successfully"}


@app.get("/hello")
def read_root():
    return {"Hello": "remover"}