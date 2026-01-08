#!/usr/bin/env python3.10
"""Create Python presentation slides as images."""

from PIL import Image, ImageDraw, ImageFont
import os

# Slide dimensions
WIDTH = 1920
HEIGHT = 1080
BACKGROUND = '#1a237e'
ACCENT = '#ffd600'
TEXT_COLOR = 'white'
SUBTITLE_COLOR = '#90caf9'

def create_slide(filename, title, content=None, is_title_slide=False):
    """Create a single slide."""
    img = Image.new('RGB', (WIDTH, HEIGHT), BACKGROUND)
    draw = ImageDraw.Draw(img)

    # Try to use a nice font, fallback to default
    try:
        title_font = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 100)
        content_font = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 60)
        bullet_font = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 50)
        subtitle_font = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 70)
    except:
        title_font = ImageFont.load_default()
        content_font = ImageFont.load_default()
        bullet_font = ImageFont.load_default()
        subtitle_font = ImageFont.load_default()

    if is_title_slide:
        # Center title slide
        # Draw title
        bbox = draw.textbbox((0, 0), title, font=title_font)
        title_width = bbox[2] - bbox[0]
        title_x = (WIDTH - title_width) // 2
        draw.text((title_x, 350), title, fill=ACCENT, font=title_font)

        # Draw subtitle
        subtitle = "A Modern Introduction"
        bbox = draw.textbbox((0, 0), subtitle, font=subtitle_font)
        subtitle_width = bbox[2] - bbox[0]
        subtitle_x = (WIDTH - subtitle_width) // 2
        draw.text((subtitle_x, 500), subtitle, fill=SUBTITLE_COLOR, font=subtitle_font)

        # Draw author
        author = "K-Dense"
        bbox = draw.textbbox((0, 0), author, font=content_font)
        author_width = bbox[2] - bbox[0]
        author_x = (WIDTH - author_width) // 2
        draw.text((author_x, 850), author, fill=SUBTITLE_COLOR, font=content_font)
    else:
        # Regular content slide
        # Draw title
        draw.text((100, 80), title, fill=ACCENT, font=title_font)

        # Draw content bullets
        if content:
            y = 280
            for item in content:
                # Draw bullet
                draw.text((100, y), "▸", fill=ACCENT, font=bullet_font)
                # Draw text
                draw.text((180, y), item, fill=TEXT_COLOR, font=bullet_font)
                y += 120

    img.save(filename)
    print(f"Created: {filename}")

# Create output directory
os.makedirs('slides', exist_ok=True)

# Slide 1: Title
create_slide(
    'slides/01_title.png',
    'Python Programming',
    is_title_slide=True
)

# Slide 2: What is Python
create_slide(
    'slides/02_what_is_python.png',
    'What is Python?',
    [
        'High-level programming language',
        'Easy to learn and read syntax',
        'Created by Guido van Rossum (1991)',
        'Most popular for beginners',
        'Used by millions worldwide'
    ]
)

# Slide 3: Key Features
create_slide(
    'slides/03_key_features.png',
    'Key Features',
    [
        'Simple and elegant syntax',
        'Cross-platform compatibility',
        'Extensive standard library',
        'Strong community support',
        'Object-oriented & functional'
    ]
)

# Slide 4: Applications
create_slide(
    'slides/04_applications.png',
    'Popular Applications',
    [
        'Web Development (Django, Flask)',
        'Data Science & AI/ML',
        'Automation & Scripting',
        'Scientific Computing',
        'Game Development'
    ]
)

# Slide 5: Getting Started
create_slide(
    'slides/05_getting_started.png',
    'Getting Started',
    [
        'Install from python.org',
        'Choose an IDE (VS Code, PyCharm)',
        'Learn basic syntax',
        'Practice with small projects',
        'Join the Python community'
    ]
)

print("\n✓ All slides created successfully!")
print("Run: python3.10 /Users/keyitan/.claude/skills/scientific-slides/scripts/slides_to_pdf.py slides/*.png -o python_presentation.pdf")
