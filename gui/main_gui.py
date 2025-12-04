import tkinter as tk
from tkinter import filedialog, messagebox
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from lossless.rle import compress as rle_compress
from lossless.huffman import compress as huffman_compress
from lossless.golomb import compress as golomb_compress
from lossless.lzw import compress as lzw_compress
from lossy.quantization import quantize_image


def run_rle(path):
    with open(path, 'r', encoding='utf-8') as f:
        data = f.read()
    compressed = rle_compress(data)
    output_path = os.path.join(os.path.dirname(path), "rle_output.txt")
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(compressed)
    print("RLE compression done")
    messagebox.showinfo("Done", "RLE compression done")


def run_huffman(path):
    with open(path, 'r', encoding='utf-8') as f:
        data = f.read()
    compressed, root = huffman_compress(data)
    output_path = os.path.join(os.path.dirname(path), "huffman_output.txt")
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(compressed)
    print("Huffman compression done")
    messagebox.showinfo("Done", "Huffman compression done")


def run_golomb(path):
    with open(path, 'r', encoding='utf-8') as f:
        data = f.read()
    compressed = golomb_compress(data)
    output_path = os.path.join(os.path.dirname(path), "golomb_output.txt")
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(compressed)
    print("Golomb compression done")
    messagebox.showinfo("Done", "Golomb compression done")


def run_lzw(path):
    with open(path, 'r', encoding='utf-8') as f:
        data = f.read()
    compressed = lzw_compress(data)
    output_path = os.path.join(os.path.dirname(path), "lzw_output.txt")
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(str(compressed))
    print("LZW compression done")
    messagebox.showinfo("Done", "LZW compression done")


def run_quantization(image_path):
    output_path = os.path.join(os.path.dirname(image_path), "compressed_image.png")
    quantize_image(image_path, levels=16, save_path=output_path)
    print("Quantization done")
    messagebox.showinfo("Done", "Quantization done")


def open_lossless():
    lossless_window = tk.Toplevel(root)
    lossless_window.title("Lossless Compression")
    lossless_window.geometry("300x250")
    
    btn1 = tk.Button(lossless_window, text="RLE", width=20, height=2, command=lambda: pick_file("rle"))
    btn1.pack(pady=10)
    
    btn2 = tk.Button(lossless_window, text="Huffman", width=20, height=2, command=lambda: pick_file("huffman"))
    btn2.pack(pady=10)
    
    btn3 = tk.Button(lossless_window, text="Golomb", width=20, height=2, command=lambda: pick_file("golomb"))
    btn3.pack(pady=10)
    
    btn4 = tk.Button(lossless_window, text="LZW", width=20, height=2, command=lambda: pick_file("lzw"))
    btn4.pack(pady=10)


def open_lossy():
    lossy_window = tk.Toplevel(root)
    lossy_window.title("Lossy Compression")
    lossy_window.geometry("300x150")
    
    btn = tk.Button(lossy_window, text="Upload Image", width=20, height=2, command=pick_image)
    btn.pack(pady=50)


def pick_file(compression_type):
    file_path = filedialog.askopenfilename(filetypes=[("Text files", "*.txt"), ("All files", "*.*")])
    if file_path:
        if compression_type == "rle":
            run_rle(file_path)
        elif compression_type == "huffman":
            run_huffman(file_path)
        elif compression_type == "golomb":
            run_golomb(file_path)
        elif compression_type == "lzw":
            run_lzw(file_path)


def pick_image():
    image_path = filedialog.askopenfilename(filetypes=[("Image files", "*.png *.jpg *.jpeg"), ("All files", "*.*")])
    if image_path:
        run_quantization(image_path)


root = tk.Tk()
root.title("Data Compression")
root.geometry("400x200")

btn_lossless = tk.Button(root, text="Lossless Compression", width=25, height=3, command=open_lossless)
btn_lossless.pack(pady=30)

btn_lossy = tk.Button(root, text="Lossy Compression", width=25, height=3, command=open_lossy)
btn_lossy.pack(pady=10)

root.mainloop()
