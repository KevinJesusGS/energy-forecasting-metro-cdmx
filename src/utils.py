import os

def create_images_dir():

    os.makedirs("images", exist_ok=True)

def create_results_dir():

    os.makedirs(
        "results",
        exist_ok=True
    )