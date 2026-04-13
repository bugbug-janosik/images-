import os
from tkinter import Tk, Label
from PIL import Image, ImageTk

folder = "fear_hunger_2"

# load image paths
images = [os.path.join(folder, f) for f in os.listdir(folder)
          if f.lower().endswith((".png", ".jpg", ".jpeg", ".gif"))]

index = 0

root = Tk()
root.title("Image Viewer")

label = Label(root)
label.pack()

def show_image():
    global index
    img = Image.open(images[index])
    # img = img.resize((800, 600))  # resize to fit window
    img = ImageTk.PhotoImage(img)
    label.config(image=img)
    label.image = img
    root.title(f"{index+1}/{len(images)} - {os.path.basename(images[index])}")

def next_image(event=None):
    global index
    index = (index + 1) % len(images)
    show_image()

def prev_image(event=None):
    global index
    index = (index - 1) % len(images)
    show_image()

# bind arrow keys
root.bind("<Right>", next_image)
root.bind("<Left>", prev_image)

show_image()
root.mainloop()