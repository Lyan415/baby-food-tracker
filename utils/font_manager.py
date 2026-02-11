import os
import requests
from PIL import ImageFont

# Using Source Han Sans TC (Adobe's build of Noto Sans CJK) which has a stable raw GitHub link
FONT_URL = "https://raw.githubusercontent.com/adobe-fonts/source-han-sans/release/OTF/TraditionalChinese/SourceHanSansTC-Regular.otf"
FONT_DIR = "fonts"
FONT_FILENAME = "SourceHanSansTC-Regular.otf"
FONT_PATH = os.path.join(FONT_DIR, FONT_FILENAME)

def get_font(size=40):
    """
    Returns a Pillow ImageFont object.
    Downloads the font if it doesn't exist locally.
    """
    # Ensure font directory exists
    if not os.path.exists(FONT_DIR):
        os.makedirs(FONT_DIR)

    # Download font if not present
    if not os.path.exists(FONT_PATH):
        print(f"Font not found. Downloading from {FONT_URL}...")
        try:
            response = requests.get(FONT_URL)
            response.raise_for_status()
            with open(FONT_PATH, "wb") as f:
                f.write(response.content)
            print("Font downloaded successfully.")
        except Exception as e:
            print(f"Error downloading font: {e}")
            # Fallback to default font if download fails
            return ImageFont.load_default()

    try:
        return ImageFont.truetype(FONT_PATH, size)
    except Exception as e:
        print(f"Error loading font: {e}")
        return ImageFont.load_default()
