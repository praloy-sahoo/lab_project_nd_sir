# 🧾 Handwritten OCR Project

## 📌 What this project does

This project reads a handwritten image and:

* Detects text using OCR
* Supports English, Hindi, Bengali
* Applies spell correction (English only)
* Saves output in JSON format
* Draws bounding boxes on image

---

## ⚙️ Requirements

Install these first:

```bash
pip install easyocr opencv-python pyspellchecker
```

---

## 📂 How to use

1. Put your image in the same folder
   Example:

```
hindi.jpeg
bengali.jpeg
english.jpeg
```

2. Open the code and change this line:

```python
process_handwritten_image("hindi.jpeg")
```

3. Run the program:

```bash
python your_file_name.py
```

---

## 🧠 Language Detection

Language is selected automatically from filename:

| Filename contains | Language used |
| ----------------- | ------------- |
| `hi` or `hindi`   | Hindi         |
| `bn` or `bengali` | Bengali       |
| anything else     | English       |

---

## 📤 Output

After running, you will get:

### 1. JSON file

```json
[
  {
    "word_id": 1,
    "text": "hello",
    "coordinates": {
      "x": 100,
      "y": 50,
      "width": 200,
      "height": 40
    }
  }
]
```

### 2. Image with boxes

```
output_with_boxes.jpg
```

---

## 🧠 How it works (simple)

1. Load image using OpenCV
2. Detect text using EasyOCR
3. Clean text
4. Apply spell correction (English only)
5. Extract bounding box
6. Save result in JSON
7. Draw boxes on image

---

