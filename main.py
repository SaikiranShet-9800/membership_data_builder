from config import KEYWORDS, SCROLL_TIMES, CONFIDENCE_THRESHOLD
from google_search import search_google_images
from downloader import download_image
from classifier import classify_image
from utils import create_folders, move_image

def run_pipeline():
    create_folders()

    for keyword in KEYWORDS:
        print(f"\nSearching Google for: {keyword}")

        urls = search_google_images(keyword, SCROLL_TIMES)

        for url in urls:
            path = download_image(url, "data/raw")
            if not path:
                continue

            label, confidence = classify_image(path)

            print(f"{label} | {confidence:.2f}")

            move_image(path, label, confidence, CONFIDENCE_THRESHOLD)


if __name__ == "__main__":
    run_pipeline()