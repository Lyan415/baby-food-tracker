from PIL import Image, ImageDraw, ImageOps
import datetime
from .font_manager import get_font

BABY_BIRTHDAY = datetime.date(2025, 6, 22)

def calculate_age(target_date):
    """
    Calculates the age of the babies on a given date.
    Returns a string like 'X 個月 Y 天'.
    """
    if isinstance(target_date, datetime.datetime):
        target_date = target_date.date()
        
    delta = target_date - BABY_BIRTHDAY
    
    if delta.days < 0:
        return "尚未出生"
    
    # Approximate calculation for months and days
    # Using a simple approximation: 30.44 days per month is standard, 
    # but for "baby age" precise calendar months are often preferred.
    # Let's use `relativedelta` flavor logic manually or keep it simple.
    
    # Simple logic:
    # months = delta.days // 30
    # days = delta.days % 30
    # return f"{months} 個月 {days} 天"

    # More precise calendar calculation
    years = target_date.year - BABY_BIRTHDAY.year
    months = target_date.month - BABY_BIRTHDAY.month
    days = target_date.day - BABY_BIRTHDAY.day
    
    if days < 0:
        months -= 1
        # Get days in previous month
        # Simply using 30 for safety to avoid complexity of calendar lib dependence if not strictly needed
        days += 30 
        
    if months < 0:
        years -= 1
        months += 12
        
    total_months = years * 12 + months
    
    return f"{total_months} 個月 {days} 天"

def create_polaroid(image_file, text_lines, filename_prefix="polaroid"):
    """
    Creates a polaroid-style image.
    
    Args:
        image_file: UploadedFile or Image object
        text_lines: List of strings to write at the bottom.
        filename_prefix: Prefix for the downloadable filename.
        
    Returns:
        PIL Image object
    """
    # 1. Load and Resize Image
    try:
        img = Image.open(image_file)
    except Exception:
        # If it's already an image object
        img = image_file
        
    # Handle EXIF rotation
    img = ImageOps.exif_transpose(img)
    
    # Target content size
    target_width = 800
    aspect_ratio = img.height / img.width
    target_height = int(target_width * aspect_ratio)
    
    img = img.resize((target_width, target_height), Image.Resampling.LANCZOS)

    # 2. Create Canvas (Polaroid Style)
    # Margins
    side_margin = 40
    top_margin = 40
    bottom_margin = 160 # Space for text
    
    canvas_width = target_width + (side_margin * 2)
    canvas_height = target_height + top_margin + bottom_margin
    
    canvas = Image.new("RGB", (canvas_width, canvas_height), "white")
    
    # 3. Paste Image
    canvas.paste(img, (side_margin, top_margin))
    
    # 4. Draw Text
    draw = ImageDraw.Draw(canvas)
    
    # Load Font
    font_size = 40
    font = get_font(size=font_size)
    text_color = (0, 0, 0)
    
    # Calculate text position (Centered horizontally in the bottom area)
    # Access text content
    full_text = "\n".join(text_lines)
    
    # Use textbbox to get dimensions (PIL 8.0+)
    left, top, right, bottom = draw.textbbox((0, 0), full_text, font=font)
    text_w = right - left
    text_h = bottom - top
    
    x_pos = (canvas_width - text_w) // 2
    y_pos = target_height + top_margin + (bottom_margin - text_h) // 2
    
    draw.text((x_pos, y_pos), full_text, font=font, fill=text_color, align="center")
    
    return canvas

