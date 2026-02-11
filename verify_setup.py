import sys
import os

# Add the project directory to sys.path so we can import utils
sys.path.append("/Users/yehlyan/文件/My Antigravity/baby-food-tracker")

from utils.font_manager import get_font, FONT_PATH
from PIL import Image, ImageDraw

def test_font_download():
    print("Testing font download...")
    font = get_font(size=20)
    if os.path.exists(FONT_PATH):
        print(f"Font successfully found at {FONT_PATH}")
        # Try creating a dummy image with text
        img = Image.new("RGB", (200, 100), "white")
        draw = ImageDraw.Draw(img)
        try:
            draw.text((10, 10), "測試中文字体", font=font, fill="black")
            print("Successfully drew text with the font.")
        except Exception as e:
            print(f"Failed to draw text: {e}")
    else:
        print("Font file not found even after get_font() called.")

if __name__ == "__main__":
    test_font_download()
