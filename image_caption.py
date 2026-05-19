import os
import torch
from PIL import Image
from transformers import BlipProcessor, BlipForConditionalGeneration

def generate_image_caption(image_path):
    """Loads an image and uses a pre-trained BLIP model to generate a caption."""
    print("Initializing BLIP model and processor (downloading weights on first run)...")
    processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
    model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model.to(device)

    try:
       
        if not os.path.exists(image_path):
            return f"Error: The file '{image_path}' does not exist in this directory."
 
        image = Image.open(image_path).convert('RGB')
        inputs = processor(images=image, return_tensors="pt").to(device)
        print(f"Analyzing '{image_path}' and generating description...")
        with torch.no_grad():
            output_tokens = model.generate(**inputs, max_new_tokens=50)
        caption = processor.decode(output_tokens[0], skip_special_tokens=True)
        return caption.capitalize()
    except Exception as e:
        return f"An error occurred: {e}"
if __name__ == "__main__":
    test_image = "family.jpg" 
    result = generate_image_caption(test_image)
    
    print("\n" + "="*50)
    print(f"GENERATED CAPTION:\n-> {result}")
    print("="*50 + "\n")