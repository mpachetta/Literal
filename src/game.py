import csv
import random as rd
import pygame

class Game:
    def __init__(self):
        self.counter = 10
        self.element = []
        self.selected_index = -1

    def define_element(self, file_name, level=1):
        file_path = f"data/{file_name}_{level}.csv"
        try:
            with open(file_path, "r", encoding="utf-8") as file:
                reader = csv.reader(file)
                self.element = list(reader)
        except FileNotFoundError:
            # If a level-specific file doesn't exist, fall back to the base file
            with open(f"data/{file_name}.csv", "r", encoding="utf-8") as file:
                reader = csv.reader(file)
                self.element = list(reader)

    def choose(self):
        self.selected_index = rd.randrange(1, len(self.element))
        return self.element[self.selected_index]

    def listen(self, sound_path):
        pygame.init()
        pygame.mixer.init()
        try:
            pygame.mixer.music.load(sound_path)
            pygame.mixer.music.play()
            while pygame.mixer.music.get_busy():
                continue
        except pygame.error as e:
            print(f"Error playing sound: {e}")

    def speaching(self):
        return self.element[self.selected_index]
