import easyocr
import cv2
import json
from spellchecker import SpellChecker
import re
 
 
# ------------------ TEXT CLEANING ------------------
def clean_text_basic(text):
    return text.strip().replace(";", "").replace("'", "").replace('"', "")
 
 
# ------------------ LANGUAGE CHECK ------------------
def is_english(text):
    return re.fullmatch(r"[A-Za-z]+", text) is not None
 
 
# ------------------ SPELL CORRECTION ------------------
def smart_correct(text, spell):
    if len(text) <= 2:
        return text
 
    if is_english(text):
        if text.lower() not in spell:
            suggestion = spell.correction(text)
            if suggestion:
                return suggestion
 
    return text
 
 
# ------------------ LANGUAGE SELECTOR ------------------
def get_reader(image_path):
    """
    Select OCR language based on filename
    (simple but effective approach)
    """
    name = image_path.lower()
 
    if "bengali" in name or "bn" in name:
        print("Using Bengali OCR")
        return easyocr.Reader(['en', 'bn'], gpu=False)
 
    elif "hindi" in name or "hi" in name:
        print("Using Hindi OCR")
        return easyocr.Reader(['en', 'hi'], gpu=False)
 
    else:
        print("Using English OCR")
        return easyocr.Reader(['en'], gpu=False)
 
 
# ------------------ MAIN FUNCTION ------------------
def process_handwritten_image(image_path, output_file="output.json"):
    print("Loading image...")
 
    image = cv2.imread(image_path)
 
    if image is None:
        print("Image not found!")
        return
 
    print("Initializing OCR...")
    reader = get_reader(image_path)
 
    print("Detecting text...")
    results = reader.readtext(image)
 
    spell = SpellChecker()
 
    output = []
    word_id = 1
 
    for (bbox, text, prob) in results:
 
        if prob > 0.35 and text.strip() != "":
 
            clean_text = clean_text_basic(text)
 
            # Apply correction only for English
            final_text = smart_correct(clean_text, spell)
 
            # Bounding box
            x_min = int(min([p[0] for p in bbox]))
            y_min = int(min([p[1] for p in bbox]))
            x_max = int(max([p[0] for p in bbox]))
            y_max = int(max([p[1] for p in bbox]))
 
            word_data = {
                "word_id": word_id,
                "text": final_text,
                "coordinates": {
                    "x": x_min,
                    "y": y_min,
                    "width": x_max - x_min,
                    "height": y_max - y_min
                }
            }
 
            output.append(word_data)
 
            # Draw bounding box
            cv2.rectangle(image, (x_min, y_min), (x_max, y_max), (0, 255, 0), 2)
 
            word_id += 1
 
    # Save JSON
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=4, ensure_ascii=False)
 
    # Save image with boxes
    cv2.imwrite("output_with_boxes.jpg", image)
 
    print("Output saved to", output_file)
    print("Bounding boxes saved as output_with_boxes.jpg")
 
 
# ------------------ RUN ------------------
if __name__ == "__main__":
    print("Starting OCR...")
 
    # Change filename here
    process_handwritten_image("hindi.jpeg")
 
    print("Done!")