import tkinter as tk
from compressmodule import compress,decompress

def compression(i,o):
    compress(i,o)

def decompression(i,o):
    decompress(i,o)    

window =tk.Tk()
window.title("Compression window")
window.geometry("600x400")

input_entry = tk.Entry(window)
output_entry = tk.Entry(window)

input_label=tk.Label(window , text ="Enter File to be Compress ")
output_label =tk.Label(window , text = "Name of the compress file ")

compress_button =tk.Button(window,text ="Compress",command=lambda:compression(input_entry.get(),output_entry.get()))

input_label.grid(row=0,column=0)
input_entry.grid(row=0,column=1)
output_label.grid(row=1,column=0)
output_entry.grid(row=1,column=1)
compress_button.grid(row =2,column=1)


# for decompression window
input_file = tk.Entry(window)
output_file = tk.Entry(window)

input_lable = tk.Label(window,text = "Enter File to be decompress ")
output_lable =tk.Label(window,text="Name of the decompress file ")

decompress_button = tk.Button(window,text="Decompress",command=lambda:decompression(input_file.get(),output_file.get()))

input_file.grid(row = 4,column=1)
output_file.grid(row=5,column =1)
input_lable.grid(row=4,column=0)
output_lable.grid(row=5,column =0)
decompress_button.grid(row =6,column =1)


window.mainloop()
