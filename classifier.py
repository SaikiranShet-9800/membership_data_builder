import torch
from PIL import Image
from transformers import CLIPProcessor, CLIPModel

device = "cuda" if torch.cuda.is_available() else "cpu"

model = CLIPModel.from_pretrained("openai/clip-vit-base-patch32").to(device)
processor = CLIPProcessor.from_pretrained("openai/clip-vit-base-patch32")

labels = [
    "a gym membership card",
    "a hotel membership card",
    "a library membership card",
    "a VIP membership card",
    "a corporate membership card",
    "a credit card",
    "a random object",
    "a landscape photo",
    "a human portrait"
]

def classify_image(image_path):
    try:
        image = Image.open(image_path).convert("RGB")

        inputs = processor(
            text=labels,
            images=image,
            return_tensors="pt",
            padding=True
        ).to(device)

        outputs = model(**inputs)
        probs = outputs.logits_per_image.softmax(dim=1)

        idx = probs.argmax().item()
        confidence = probs[0][idx].item()

        return labels[idx], confidence
    except:
        return "corrupted", 0.0