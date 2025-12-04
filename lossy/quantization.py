from PIL import Image
import numpy as np


def quantize_image(image_path, levels=16, save_path="compressed_image.png"):
    pic = Image.open(image_path).convert('L')
    pixels = np.array(pic)
    
    step = 256 // levels
    quantized = (pixels // step) * step
    
    result = Image.fromarray(quantized.astype(np.uint8))
    result.save(save_path)
    print(f"Compressed image saved as {save_path}")
    result.show()


if __name__ == "__main__":
    quantize_image("sample_image.png", levels=16)
