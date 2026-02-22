import requests
import os
import uuid

def download_image(url, save_dir):
    try:
        response = requests.get(url, timeout=5)
        if response.status_code != 200:
            return None

        filename = f"{uuid.uuid4()}.jpg"
        filepath = os.path.join(save_dir, filename)

        with open(filepath, "wb") as f:
            f.write(response.content)

        return filepath
    except:
        return None