"""
HTML to PNG Converter
Converts HTML files or HTML strings to PNG images
"""
from html2image import Html2Image
import os
import shutil
import sys

def convert_with_html2image(html_input, output_path, from_file=False):
    """
    Convert HTML to PNG using html2image
    
    Args:
        html_input: Path to HTML file (if from_file=True) or HTML string
        output_path: Path where PNG should be saved
        from_file: If True, html_input is treated as a file path
    
    Installation:
        pip install html2image
        Requires Chrome or Chromium installed
    """
    hti = Html2Image()
    
    output_dir = os.path.dirname(output_path) or '.'
    output_file = os.path.basename(output_path)
    
    if from_file:
        # Check if file exists
        if not os.path.exists(html_input):
            print(f"✗ Error: HTML file not found: {html_input}")
            return False
            
        with open(html_input, 'r', encoding='utf-8') as f:
            html_content = f.read()
        hti.screenshot(html_str=html_content, save_as=output_file, size=(1920, 1080))
    else:
        hti.screenshot(html_str=html_input, save_as=output_file, size=(1920, 1080))
    
    # Move file to correct location if needed
    if output_dir != '.' and os.path.exists(output_file):
        os.makedirs(output_dir, exist_ok=True)
        shutil.move(output_file, output_path)
    
    print(f"✓ Image saved to {output_path}")
    return True


def main():
    """Run from command line"""
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python script.py <html_file> [output_file]")
        print("\nExample:")
        print("  python script.py input.html output.png")
        print("  python script.py input.html  (saves as input.png)")
        sys.exit(1)
    
    html_file = sys.argv[1]
    
    # Default output name based on input
    if len(sys.argv) >= 3:
        output_file = sys.argv[2]
    else:
        output_file = os.path.splitext(html_file)[0] + ".png"
    
    convert_with_html2image(html_file, output_file, from_file=True)


# EXAMPLE USAGE
if __name__ == "__main__":
    # Run from command line
    if len(sys.argv) > 1:
        main()
    else:
        # Example: Convert from file path
        html_file_path = "example.html"  # Change this to your HTML file path
        output_path = "output.png"
        
        convert_with_html2image(html_file_path, output_path, from_file=True)