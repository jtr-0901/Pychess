import os
from PIL import Image

def main():
    assets_dir = os.path.dirname(os.path.abspath(__file__))
    logo_path = os.path.join(assets_dir, 'logo.jpg')
    ico_path = os.path.join(assets_dir, 'icon.ico')
    
    if os.path.exists(logo_path):
        print(f"Opening {logo_path}...")
        img = Image.open(logo_path)
        # Convert to RGBA and save as ICO with standard sizes
        img.save(ico_path, format='ICO', sizes=[(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)])
        print(f"Icon saved successfully at {ico_path}!")
    else:
        print(f"Error: {logo_path} not found.")

if __name__ == '__main__':
    main()
