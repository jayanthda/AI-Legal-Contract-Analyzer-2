from pdf2image import convert_from_path
import easyocr
import os

# Path to Poppler
POPPLER_PATH = r"C:\poppler\Library\bin"

# Initialize EasyOCR (only once)
reader = easyocr.Reader(['en'])

def extract_text(pdf_path):
    try:
        pages = convert_from_path(
            pdf_path,
            poppler_path=POPPLER_PATH
        )

        extracted_text = ""

        for i, page in enumerate(pages):
            print(f"Processing Page {i+1}/{len(pages)}")

            image_path = f"uploads/page_{i}.png"

            page.save(image_path, "PNG")

            result = reader.readtext(image_path, detail=0)

            extracted_text += "\n".join(result)
            extracted_text += "\n\n"

            print(f"Page {i+1} completed")

            os.remove(image_path)

        return extracted_text

    except Exception as e:
        print("OCR Error:", e)
        return None