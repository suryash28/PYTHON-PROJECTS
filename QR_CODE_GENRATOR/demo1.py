from tkinter import *
import pyqrcode
from PIL import Image, ImageTk
import os

root = Tk()
root.title("QR Code Generator")

# Global reference to update the image
image_label = None

def generate():
    global image_label
    link_name = name_entry.get()
    link = link_entry.get()
    
    if not link_name or not link:
        return  # Add a warning message if desired

    file_name = link_name + ".png"
    
    # Generate QR code and save as PNG
    url = pyqrcode.create(link)
    url.png(file_name, scale=8)
    
    # Open the image and display it
    image = ImageTk.PhotoImage(Image.open(file_name))
    
    if image_label:
        image_label.configure(image=image)
        image_label.image = image
    else:
        image_label = Label(image=image)
        image_label.image = image
        canvas.create_window(200, 350, window=image_label)

# GUI layout
canvas = Canvas(root, width=400, height=600)
canvas.pack()

app_label = Label(root, text='QR Code Generator', fg='blue', font=('Arial', 30))
canvas.create_window(200, 50, window=app_label)

name_label = Label(root, text="Link name")
link_label = Label(root, text="Link")
canvas.create_window(200, 100, window=name_label)
canvas.create_window(200, 160, window=link_label)

name_entry = Entry(root)
link_entry = Entry(root)
canvas.create_window(200, 130, window=name_entry)
canvas.create_window(200, 180, window=link_entry)

button = Button(text='Generate QR Code', command=generate)
canvas.create_window(200, 230, window=button)

root.mainloop()
