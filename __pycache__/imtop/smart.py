import os
import textwrap
from PIL import Image
import google.generativeai as genai
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader

# --- CONFIGURATION ---
# Replace with your actual API key or set it as an environment variable
API_KEY = os.getenv("GOOGLE_API_KEY", "YOUR_API_KEY_HERE")
OUTPUT_FILENAME = "smart_analysis.pdf"

# Configure Gemini
genai.configure(api_key=API_KEY)

def analyze_image(image_path):
    """
    Sends the image to Gemini Flash to get a transcription or description.
    """
    print(f"Analyzing {image_path} with Gemini...")
    
    try:
        # Use Gemini 1.5 Flash for fast, multimodal processing
        model = genai.GenerativeModel('gemini-1.5-flash')
        
        img = Image.open(image_path)
        
        prompt = """
        Analyze this image for a PDF report. 
        1. If it contains text, transcribe it exactly (OCR).
        2. If it is a chart or graph, explain the key trends.
        3. If it is a scene, describe it in detail.
        Provide a structured, professional response suitable for a document.
        """
        
        response = model.generate_content([prompt, img])
        return response.text
    except Exception as e:
        return f"Error analyzing image: {str(e)}"

def create_smart_pdf(image_path, analysis_text, output_filename):
    """
    Generates a PDF containing the image and the AI analysis.
    """
    print(f"Generating PDF: {output_filename}...")
    
    c = canvas.Canvas(output_filename, pagesize=letter)
    width, height = letter
    
    # 1. Add Title
    c.setFont("Helvetica-Bold", 18)
    c.drawString(50, height - 50, "Smart Image Analysis Report")
    
    # 2. Add Image (Resizing to fit)
    try:
        img = Image.open(image_path)
        img_w, img_h = img.size
        aspect = img_h / float(img_w)
        
        # Target width for PDF (margins are 50)
        display_width = 500
        display_height = display_width * aspect
        
        # Check if image is too tall, scale down if needed
        if display_height > 400:
            display_height = 400
            display_width = display_height / aspect

        # Draw image
        c.drawImage(image_path, 50, height - 70 - display_height, width=display_width, height=display_height)
        
        text_start_y = height - 90 - display_height
    except Exception as e:
        print(f"Could not load image for PDF: {e}")
        text_start_y = height - 100

    # 3. Add Gemini Analysis Text
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, text_start_y, "AI Generated Insights:")
    
    c.setFont("Helvetica", 10)
    text_y = text_start_y - 20
    
    # Wrap text to fit page width
    wrapped_text = textwrap.wrap(analysis_text, width=90) # Adjust char width based on font size
    
    for line in wrapped_text:
        if text_y < 50: # Start new page if we run out of space
            c.showPage()
            c.setFont("Helvetica", 10)
            text_y = height - 50
            
        c.drawString(50, text_y, line)
        text_y -= 14 # Line height

    c.save()
    print(f"Success! PDF saved to {output_filename}")

def main():
    # 1. Get image path from user
    image_path = input("Enter the path to your image file (e.g., image.jpg): ").strip('"')
    
    if not os.path.exists(image_path):
        print("Error: File not found.")
        return

    # 2. Get Analysis from Gemini
    analysis = analyze_image(image_path)
    print("-" * 30)
    print("Gemini Analysis Preview:")
    print(analysis[:200] + "...") # Show preview
    print("-" * 30)

    # 3. Create PDF
    create_smart_pdf(image_path, analysis, OUTPUT_FILENAME)

if __name__ == "__main__":
    main()