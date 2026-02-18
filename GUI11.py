import tkinter as tk
from PIL import Image, ImageTk

def main():
    root = tk.Tk()
    root.title("Background Image Example")
    root.geometry("900x500")
    # Load the image
    image = Image.open("Krishna.jpg")
    background_image = ImageTk.PhotoImage(image)

    # Create a canvas
    canvas = tk.Canvas(root, width=image.width, height=image.height)
    canvas.pack(fill="both", expand=True)

    # Create a background image on the canvas
    canvas.create_image(850, 0, anchor="n", image=background_image)

    # You can add other widgets here
    button= tk.Button(root, text="Krishna Agarwal")
    canvas.create_window(850, 500, window=button)

    root.mainloop()

if __name__ == "__main__":
    main()
