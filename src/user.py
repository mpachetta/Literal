import pandas as pd
import os
from tkinter import PhotoImage, filedialog as fd
from PIL import Image, ImageTk

class User:
    def __init__(self):
        self.user_name = ""
        self.user_password = ""
        self.user_img = None
        self.user_stars = 0
        self.level = 1

    def set_name(self, name):
        self.user_name = name
        self.load_level()

    def get_name(self):
        return self.user_name

    def give_stars(self, points):
        self.user_stars += points
        df = pd.read_csv("data/usuarios.csv")
        index = df[df["name"] == self.user_name].index[0]
        df.at[index, "stars"] = self.user_stars
        self.level_up()
        df.to_csv("data/usuarios.csv", index=False)

    def publish_stars(self):
        return f"{self.user_stars} puntos"

    def load_level(self):
        df = pd.read_csv("data/usuarios.csv")
        self.level = df[df["name"] == self.user_name]["level"].values[0]

    def level_up(self):
        if self.user_stars > self.level * 100:
            self.level += 1
            df = pd.read_csv("data/usuarios.csv")
            index = df[df["name"] == self.user_name].index[0]
            df.at[index, "level"] = self.level
            df.to_csv("data/usuarios.csv", index=False)

    def get_user_img(self):
        image_path = f"Images_user/{self.get_name()}.png"
        if os.path.exists(image_path):
            self.user_img = PhotoImage(file=image_path)
        else:
            self.user_img = PhotoImage(file="assets/usuario.png")

    def change_user_img(self):
        file_path = fd.askopenfilename()
        if file_path:
            image = Image.open(file_path)
            resized_img = image.resize((32, 32))
            save_dir = "Images_user"
            if not os.path.exists(save_dir):
                os.makedirs(save_dir)
            filename = f"{self.get_name()}.png"
            save_path = os.path.join(save_dir, filename)
            resized_img.save(save_path)
            self.user_img = ImageTk.PhotoImage(resized_img)
