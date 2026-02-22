import os
import shutil

def create_folders():
    folders = [
        "data/raw",
        "data/gym",
        "data/hotel",
        "data/library",
        "data/vip",
        "data/corporate",
        "data/other_membership",
        "data/non_relevant"
    ]

    for folder in folders:
        os.makedirs(folder, exist_ok=True)


def move_image(path, label, confidence, threshold):
    filename = os.path.basename(path)

    if confidence < threshold:
        dest = "data/non_relevant"

    elif "gym" in label:
        dest = "data/gym"

    elif "hotel" in label:
        dest = "data/hotel"

    elif "library" in label:
        dest = "data/library"

    elif "vip" in label.lower():
        dest = "data/vip"

    elif "corporate" in label:
        dest = "data/corporate"

    elif "membership" in label:
        dest = "data/other_membership"

    else:
        dest = "data/non_relevant"

    shutil.move(path, os.path.join(dest, filename))