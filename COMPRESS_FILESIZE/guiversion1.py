import tkinter as tk
from compressmodule import compress,decompress
from tkinter import filedialog

def openfile():
    filename = filedialog.askopenfilename(initialdir='/',title="Select a file to be compress ")
    return filename

def compression(i,o):
    compress(i,o)

def decompression(i,o):
    decompress(i,o)    

window =tk.Tk()
window.title("Compression window")
window.geometry("200x200")

title_label=tk.Label(window , text ="Compressin Decompressiom Engine ")
input_label=tk.Label(window , text ="click here for compression ")
output_label =tk.Label(window , text = "click here for decompression ")
input_label.grid(row=2,column=4)
output_label.grid(row=6,column=4)
title_label.grid(row =0,column=4)

compress_button =tk.Button(window,text ="Compress",command=lambda:compression(openfile(),"output1.txt"))
compress_button.grid(row =4,column=4)

decompress_button = tk.Button(window,text="Decompress",command=lambda:decompression(openfile(),"decompress_outpt.txt"))
decompress_button.grid(row =8,column =4)

window.mainloop()
