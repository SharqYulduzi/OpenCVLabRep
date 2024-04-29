import time
from os import listdir, getcwd, makedirs
from os.path import join, isfile, exists
from rembg import remove


def remove_bg(images_folder: str, output_folder: str):
    extensions = ['.png', '.jpg', '.jpeg']

    if not exists(output_folder):
        makedirs(output_folder)

    for filename in listdir(images_folder):
        filepath = join(images_folder, filename)

        if not isfile(filepath) or not any(filepath.endswith(ext) for ext in extensions):
            continue

        with open(filepath, "rb") as f:
            img = f.read()

        result = remove(img)

        output_path = join(output_folder, filename)
        with open(output_path, "wb") as f:
            f.write(result)



