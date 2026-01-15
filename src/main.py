from tkinter import *
import random as rd
import re
import pygame
import speech_recognition as sr
import csv
import os
from tkinter import ttk
from PIL import Image, ImageTk
import pandas as pd
from tkinter import filedialog as fd

from user import User
from game import Game
from base_screen import BaseScreen

colors = ["#88F2A2", "#7D7ABF", "#F2C335", "#D93B84", "#F2D649","#60A140"]


class MainScreen(BaseScreen):
    def __init__(self, root):
        super().__init__(root)
        self.root.geometry("350x600")

        self.title = self.add_widget(Label(self.root, text="PALABRERO", font=("Fun Blob", 35),fg=colors[5]), pack={'pady': 20})
        self.img_logo = PhotoImage(file="assets/rompecabezas256.png")
        self.container1 = self.add_widget(Frame(self.root))
        self.logo = self.add_widget(ttk.Label(self.container1, image=self.img_logo), grid={'row': 0, 'columnspan': 2})
        self.btn_style = ttk.Style()
        self.btn_style.configure("MyButton.TButton", font=("Serif", 12))
        self.login_button = self.add_widget(ttk.Button(self.container1, text="Iniciar sesión", command=self.login, style="MyButton.TButton"), grid={'row': 1, 'column': 0, 'pady': 20})
        self.signup_button = self.add_widget(ttk.Button(self.container1, text="Registrarse", style="MyButton.TButton", command=self.signup), grid={'row': 1, 'column': 1, 'pady': 20})

        self.img_exit = PhotoImage(file="assets/off.png")
        self.exit = self.add_widget(Button(self.container1, text="Salir", image=self.img_exit, command=self.app_exit), grid={'columnspan': 2, 'row': 2, 'pady': 35})
        self.creditos = self.add_widget(Button(self.container1, text="Créditos", command=self.ir_creditos), grid={'columnspan': 2, 'row': 3, 'pady': 35})

        self.container = self.add_widget(Label(self.root))
        self.label_username = Label(self.container, text="Nombre de usuario: ")
        self.entry_username = Entry(self.container)
        self.label_pasword = Label(self.container, text="Ingrese una clave: ")
        self.entry_password = Entry(self.container, show="*")
        self.label_pasword_repeat = Label(
            self.container, text="Repita la clave: ")
        self.entry_password_repeat = Entry(self.container, show="*")
        self.button_signup = ttk.Button(
            self.container, text="Registrarse", command=self.datos_completos, style="MyButton.TButton")
        self.button_login = ttk.Button(self.container, text="Ingresar", command=lambda: self.login_comprobate(
            self.entry_username.get(), self.entry_password.get()), style="MyButton.TButton")
        self.button_back = Button(
            self.container, text="Volver", command=self.volver)
        self.container.pack_forget()

    def login(self):
        self.clean()
        self.title = self.add_widget(Label(self.root, text="PALABRERO", font=("Fun Blob", 35),fg=colors[5]), pack={'pady': 20})
        self.container1 = self.add_widget(Frame(self.root))
        self.logo = self.add_widget(ttk.Label(self.container1, image=self.img_logo), grid={'row': 0, 'column': 0})
        self.container = self.add_widget(Label(self.root))

        self.add_widget(Label(self.container, text="Nombre de usuario: "), grid={'column': 0, 'row': 0, 'pady': 10})
        self.entry_username = self.add_widget(Entry(self.container), grid={'column': 1, 'row': 0, 'pady': 10})
        self.add_widget(Label(self.container, text="Ingrese una clave: "), grid={'column': 0, 'row': 1, 'pady': 10})
        self.entry_password = self.add_widget(Entry(self.container, show="*"), grid={'column': 1, 'row': 1, 'pady': 10})
        self.add_widget(ttk.Button(self.container, text="Ingresar", command=lambda: self.login_comprobate(
            self.entry_username.get(), self.entry_password.get()), style="MyButton.TButton"), grid={'columnspan': 2, 'row': 2, 'pady': 10})
        self.add_widget(Button(self.container, text="Volver", command=self.volver), grid={'columnspan': 2, 'row': 3})


    def login_comprobate(self, name, clave):
        if self.entry_username.get() and self.entry_password.get():
            df = pd.read_csv("data/usuarios.csv")
            if name in df['name'].values:
                row = df[df['name'] == name].index[0]
                if df.at[row, 'clave'] == clave:
                    result = df[(df["name"] == name) & (df["clave"] == clave)]
                    current_user.user_stars = int(result["stars"].values[0])
                    current_user.set_name(name)
                    current_user.publish_stars()
                    self.go_to_second_screen()
                    return True
                else:
                    self.ventana_aviso("El usuario o clave son incorrectos")
                    return False
            else:
                self.ventana_aviso("El usuario o clave son incorrectos")
                return False

    def signup(self):
        self.clean()
        self.title = self.add_widget(Label(self.root, text="PALABRERO", font=("Fun Blob", 35),fg=colors[5]), pack={'pady': 20})
        self.container1 = self.add_widget(Frame(self.root))
        self.logo = self.add_widget(ttk.Label(self.container1, image=self.img_logo), grid={'row': 0, 'column': 0})
        self.container = self.add_widget(Label(self.root))
        self.add_widget(Label(self.container, text="Nombre de usuario: "), grid={'column': 0, 'row': 0, 'pady': 10})
        self.entry_username = self.add_widget(Entry(self.container), grid={'column': 1, 'row': 0, 'pady': 10})
        self.add_widget(Label(self.container, text="Ingrese una clave: "), grid={'column': 0, 'row': 1, 'pady': 10})
        self.entry_password = self.add_widget(Entry(self.container, show="*"), grid={'column': 1, 'row': 1, 'pady': 10})
        self.add_widget(Label(self.container, text="Repita la clave: "), grid={'column': 0, 'row': 2, 'pady': 10})
        self.entry_password_repeat = self.add_widget(Entry(self.container, show="*"), grid={'column': 1, 'row': 2, 'pady': 10})
        self.add_widget(ttk.Button(self.container, text="Registrarse", command=self.datos_completos, style="MyButton.TButton"), grid={'columnspan': 2, 'row': 3, 'pady': 10})
        self.add_widget(Button(self.container, text="Volver", command=self.volver), grid={'columnspan': 2, 'row': 4})


    def signup_create(self, name, clave, clave1):
        with open("data/usuarios.csv", "r") as file:
            reader = csv.reader(file)
            try:
                usuarios = [row[0] for row in reader]
            except IndexError:
                self.ventana_aviso("El archivo CSV no contiene la columna requerida")
                return False
        if name in usuarios:
            self.ventana_aviso("El usuario ya existe.")
            return False
        if clave != clave1:
            self.ventana_aviso("Las claves no coinciden.")
            return False
        with open("data/usuarios.csv", "a", newline="\n") as file:
            writer = csv.writer(file)
            writer.writerow([name, clave, 0.0])
        self.ventana_aviso("Usuario creado exitosamente.")
        self.login()

    def ventana_aviso(self, msj):
        ventana = Toplevel(self.root)
        ventana.geometry("250x100+100+100")
        ventana.title("Aviso")
        Label(ventana, text=msj).pack(pady=10)
        Button(ventana, text="Cerrar", command=ventana.destroy).pack(pady=5)


    def datos_completos(self):
        if self.entry_username.get() and self.entry_password.get() and self.entry_password_repeat.get():
            self.signup_create(self.entry_username.get(), self.entry_password.get(), self.entry_password_repeat.get())
        else:
            self.ventana_aviso("Hay campos sin completar")

    def ir_creditos(self):
        self.clean()
        Creditos(self.root)

    def volver(self):
        self.clean()
        MainScreen(root)

    def app_exit(self):
        self.root.destroy()

    def go_to_second_screen(self):
        self.clean()
        SecondScreen(self.root)


class Creditos(BaseScreen):
    def __init__(self, root):
        super().__init__(root)
        self.credito_title = self.add_widget(Label(text="PALABRERO", font=("Fun Blob", 35),fg=colors[5]), pack={'pady': 20})
        with open("credito_app.txt", "r", encoding="UTF-8") as f:
            credito_text = f.read()
        self.credito_app = self.add_widget(Message(self.root, text=credito_text, bg=colors[4], width=300))
        self.img_cc = Image.open("assets/cc.png")
        self.img_cc_tk = ImageTk.PhotoImage(self.img_cc)
        self.img_label = self.add_widget(Label(self.root, image=self.img_cc_tk), pack={'pady': 20})
        self.credito_exit = self.add_widget(Button(self.root, text="Volver", command=self.go_back))

    def go_back(self):
        self.clean()
        MainScreen(root)


class SecondScreen(BaseScreen):
    def __init__(self, root):
        super().__init__(root)
        self.label_box = self.add_widget(Frame(self.root,bg=colors[2]), pack={'pady': 5})
        self.img_0 = PhotoImage(file="assets/exit.png")

        self.style = ttk.Style()
        self.style.configure("Label.User.TLabel", font=(14),width=14, height=3, background=colors[2])

        current_user.get_user_img()
        self.label_username = self.add_widget(ttk.Label(
            self.label_box, text=current_user.get_name(), image=current_user.user_img, compound="left",style="Label.User.TLabel"), grid={'column': 0, 'row': 0})
        self.label_username.bind("<Button-1>",self.new_user_img)
        self.label_stars = self.add_widget(ttk.Label(
            self.label_box, text=current_user.publish_stars(), style="Label.User.TLabel"), grid={'column': 1, 'row': 0})
        self.log_out = self.add_widget(Button(
            self.label_box, image=self.img_0, command=self.exit), grid={'column': 2, 'row': 0})

        self.img_1 = PhotoImage(file="assets/spell-check1.png")
        self.img_2 = PhotoImage(file="assets/microphone1.png")
        self.img_3 = PhotoImage(file="assets/auditory1.png")
        self.img_4 = PhotoImage(file="assets/learning1.png")
        self.img_7 = PhotoImage(file="assets/sentence1.png")

        self.button1 = self.add_widget(Button(self.root, image=self.img_1,
                              bd="0", command=self.go_to_screen1))
        self.button2 = self.add_widget(Button(self.root, image=self.img_2,
                              text="Opción 2", bd="0", command=self.go_to_screen2))
        self.button3 = self.add_widget(Button(self.root, image=self.img_3,
                              text="Opción 3", bd="0", command=self.go_to_screen3))
        self.button4 = self.add_widget(Button(self.root, image=self.img_4,
                              text="Opción 4", bd="0", command=self.go_to_screen4))
        self.button5 = self.add_widget(Button(self.root, image=self.img_7,
                              text="Opción 5", bd="0", command=self.go_to_screen5))
        self.label_username["bg"] = colors[2]
        self.label_stars["bg"] = colors[4]

    def new_user_img(self,event):
        current_user.change_user_img()
        self.clean()
        SecondScreen(root)

    def exit(self):
        self.clean()
        MainScreen(self.root)

    def go_to_screen1(self):
        self.clean()
        Screen1(self.root)

    def go_to_screen2(self):
        self.clean()
        Screen2(self.root)

    def go_to_screen3(self):
        self.clean()
        Screen3(self.root)

    def go_to_screen4(self):
        self.clean()
        Screen4(self.root)

    def go_to_screen5(self):
        self.clean()
        Screen5(self.root)


class Screen1(BaseScreen):
    def __init__(self, root):
        super().__init__(root)
        self.screen1_title = self.add_widget(Label(self.root, text="Escucha y escribe:", font=(
            "Calibri", 12), bg=colors[1], fg="white"), pack={'fill': X})
        self.screen1_listen_ico = PhotoImage(file="assets/listen.png")
        self.screen1_listen = self.add_widget(Button(
            self.root, text="Escuchar", bd="0", width="350", image=self.screen1_listen_ico), pack={'pady': 20})
        self.screen1_entry = self.add_widget(Entry(
            self.root, font=(14), fg="blue", justify="center"), pack={'pady': 20})

        self.btn_style = ttk.Style()
        self.btn_style.configure("MyButton.TButton", font=("Verdana", 12))

        self.valuation_button = self.add_widget(ttk.Button(
            self.root, text="Comprobar", style="MyButton.TButton"), pack={'ipadx': 6, 'ipady': 2})
        self.back_button = self.add_widget(Button(
            self.root, text="Volver", command=self.go_back), pack={'side': "bottom", 'pady': 10})

        self.current_game = Game()
        self.counter = 10
        self.used_elements = []
        self.root.after(1000, lambda: self.play())
        self.current_game.define_element("palabras", level=current_user.level)

    def play(self):
        self.elemento_elegido = self.current_game.choose()
        if self.elemento_elegido not in self.used_elements:
            self.used_elements.append(self.elemento_elegido)
            self.current_game.listen(self.elemento_elegido[0])
            self.screen1_entry.focus_set()
            self.screen1_listen.config(
                command=lambda: self.current_game.listen(self.elemento_elegido[0]))

            self.valuation_button.config(command=lambda: self.evaluate_spelling(
                self.elemento_elegido[1], self.screen1_entry.get()))

    def evaluate_spelling(self, arg, answer):
        is_correct = re.match(arg, answer, re.IGNORECASE)
        self.show_feedback(is_correct)
        if is_correct:
            current_user.give_stars(10)
        self.screen1_entry.delete("0", "end")
        self.counter -= 1
        self.end_screen()

    def show_feedback(self, is_correct):
        if is_correct:
            message = f"¡Muy bien!\n\nTienes {current_user.publish_stars()}"
            bg_color = colors[0]
        else:
            message = "Intenta la próxima"
            bg_color = colors[3]

        self.screen1_notice = Frame(self.root, bg=bg_color)
        self.screen1_label = Label(self.screen1_notice, text=message, font=(14), bg=bg_color)
        self.screen1_label.pack()
        self.screen1_notice.pack(ipadx=10, ipady=30, expand=True, fill=X)
        self.root.after(2000, self.screen1_notice.destroy)

    def end_screen(self):
        if self.counter < 1:
            self.root.after(2000, self.go_back)
        else:
            self.root.after(2200, self.play)

    def go_back(self):
        self.clean()
        SecondScreen(self.root)


class Screen2(BaseScreen):
    def __init__(self, root):
        super().__init__(root)
        self.screen2_title = self.add_widget(Label(self.root, text="Lee en voz alta", font=(
            "Calibri", 12), bg=colors[1], fg="white"), pack={'fill': X})
        self.screen2_label1 = self.add_widget(Label(
            self.root, font=("Comic Sans", 15), bg=colors[2]), pack={'fill': X, 'pady': 20, 'ipady': 10})
        self.img_6 = PhotoImage(file="assets/microfono.png")
        self.img_5 = PhotoImage(file="assets/microfono_bn.png")
        self.screen2_microphone = self.add_widget(Button(
            self.root, image=self.img_6, relief="flat"), pack={'pady': 20})

        self.img_9 = PhotoImage(file="assets/siguiente.png")
        self.next_button = self.add_widget(Button(
            self.root, text="Siguiente", image=self.img_9, command=self.play), pack={})

        self.back_button = self.add_widget(Button(
            self.root, text="Volver", command=self.go_back), pack={'side': "bottom", 'pady': 10})

        self.current_game = Game()
        self.current_game.define_element("palabras", level=current_user.level)
        self.counter = 10
        self.used_elements = []
        self.root.after(1000, lambda: self.play())
        self.audio = None

    def iniciar_grabacion(self, event):
        r = sr.Recognizer()
        mic = sr.Microphone()
        with mic as source:
            self.audio = r.listen(source)

    def finalizar_grabacion(self, event):
        r = sr.Recognizer()
        try:
            text = r.recognize_google(self.audio, language="es-ES")
            is_correct = re.search(self.elemento_elegido[1], text, re.IGNORECASE)
            self.show_feedback(is_correct, self.elemento_elegido[1])
            if is_correct:
                current_user.give_stars(10)
        except sr.UnknownValueError:
            self.show_feedback(False, error_message="No se pudo entender el audio")
        except sr.RequestError as e:
            self.show_feedback(False, error_message=f"Error en la solicitud: {e}")
        self.counter -= 1
        self.end_screen()

    def show_feedback(self, is_correct, correct_answer=None, error_message=None):
        if error_message:
            message = error_message
            bg_color = colors[3]
        elif is_correct:
            message = f"¡Muy bien!\n{correct_answer}\nTienes {current_user.publish_stars()}"
            bg_color = colors[0]
        else:
            message = "Intenta la próxima"
            bg_color = colors[3]

        self.screen2_notice = Frame(self.root, bg=bg_color)
        self.screen2_label = Label(self.screen2_notice, text=message, font=(14), bg=bg_color)
        self.screen2_label.pack()
        self.screen2_notice.pack(ipadx=10, ipady=30, expand=True, fill=X)
        self.root.after(2000, self.screen2_notice.destroy)


    def end_screen(self):
        if self.counter < 1:
            self.root.after(2000, self.go_back)
        else:
            self.root.after(2200, self.play)

    def play(self):
        self.elemento_elegido = self.current_game.choose()
        if self.elemento_elegido not in self.used_elements:
            self.used_elements.append(self.elemento_elegido)
            self.screen2_label1.config(text=self.elemento_elegido[1])
            self.screen2_microphone.bind("<Button-1>", self.iniciar_grabacion)
            self.screen2_microphone.bind("<ButtonRelease-1>", self.finalizar_grabacion)

    def go_back(self):
        self.clean()
        SecondScreen(self.root)


class Screen3(BaseScreen):
    def __init__(self, root):
        super().__init__(root)
        self.screen3_title = self.add_widget(Label(self.root, text="Escucha y escribe la frase:", font=(
            "Calibri", 12), bg=colors[1], fg="white"), pack={'fill': X})
        self.screen3_listen_ico = PhotoImage(file="assets/listen.png")
        self.screen3_listen = self.add_widget(Button(
            self.root, text="Escuchar", bd="0", width="350", image=self.screen3_listen_ico), pack={'pady': 20})
        self.screen3_board = self.add_widget(Text(
            self.root, width=35, height=5, bg=colors[0], wrap="word", font=(20)), pack={'pady': 20})

        self.screen3_options_box = self.add_widget(Frame(self.root, width=300), pack={'pady': 10})

        self.img_8 = PhotoImage(file="assets/deshacer.png")
        self.screen3_deshacer = self.add_widget(Button(self.root, image=self.img_8), pack={'pady': 10})

        self.btn_style = ttk.Style()
        self.btn_style.configure("MyButton.TButton", font=("Verdana", 12))

        self.valuation_button = self.add_widget(ttk.Button(
            self.root, text="Comprobar", style="MyButton.TButton"), pack={'pady': 25})
        self.back_button = self.add_widget(Button(
            self.root, text="Volver", command=self.go_back), pack={'side': "bottom", 'pady': 10})

        self.current_game = Game()
        self.counter = 10
        self.used_elements = []
        self.root.after(1000, lambda: self.play())
        self.current_game.define_element("frases", level=current_user.level)

    def play(self):
        self.elemento_elegido = self.current_game.choose()
        if self.elemento_elegido not in self.used_elements:
            self.used_elements.append(self.elemento_elegido)
            self.current_game.listen(self.elemento_elegido[0])
            self.screen3_board.focus_set()
            self.screen3_listen.config(
                command=lambda: self.current_game.listen(self.elemento_elegido[0]))

            self.segmentar = self.elemento_elegido[1].split(" ")
            self.propuesta = rd.sample(self.segmentar, k=len(self.segmentar))
            self.display_word_buttons()

            self.valuation_button.config(command=lambda: self.evaluate_spelling(
                self.elemento_elegido[1], self.screen3_board.get(1.0, END).strip()))

    def display_word_buttons(self):
        for widget in self.screen3_options_box.winfo_children():
            widget.destroy()
        i = 0
        y = 0
        for x in self.propuesta:
            button = Button(self.screen3_options_box, text=x, font=("Comic Sans", 13), bg="white", relief="flat", highlightthickness=0)
            button.grid(row=y, column=i, padx=5, pady=5)
            button.bind("<Button-1>", self.apretar)
            i += 1
            if i > 4:
                i = 0
                y += 1
        self.screen3_deshacer.config(command=self.deshacer_apretados)


    def apretar(self, event):
        valor = event.widget.cget("text")
        self.screen3_board.insert("end", valor + " ")
        event.widget.destroy()

    def deshacer_apretados(self):
        self.screen3_board.delete("1.0", END)
        self.display_word_buttons()

    def evaluate_spelling(self, arg, answer):
        is_correct = re.match(arg, answer)
        self.show_feedback(is_correct)
        if is_correct:
            current_user.give_stars(10)

        self.screen3_board.delete("1.0", "end")
        for child in self.screen3_options_box.winfo_children():
            child.destroy()
        self.counter -= 1
        self.end_screen()

    def show_feedback(self, is_correct):
        if is_correct:
            message = f"¡Muy bien!\n\nTienes {current_user.publish_stars()}"
            bg_color = colors[0]
        else:
            message = "Intenta la próxima"
            bg_color = colors[3]

        self.screen3_notice = Frame(self.root, bg=bg_color)
        self.screen3_label = Label(self.screen3_notice, text=message, font=(14), bg=bg_color)
        self.screen3_label.pack()
        self.screen3_notice.pack(ipadx=10, ipady=30, expand=True, fill=X)
        self.root.after(2000, self.screen3_notice.destroy)


    def end_screen(self):
        if self.counter < 1:
            self.root.after(2000, self.go_back)
        else:
            self.root.after(2200, self.play)

    def go_back(self):
        self.clean()
        SecondScreen(self.root)


class Screen4(BaseScreen):
    def __init__(self, root):
        super().__init__(root)
        self.screen4_title = self.add_widget(Label(self.root, text="Lee con atención y elige la respuesta correcta:", font=(
            "Calibri", 12), bg=colors[1], fg="white"), pack={'fill': X})

        self.screen4_sentence = self.add_widget(Message(
            self.root, text="", width=250, font=("Comic Sans MS", 14), bg="lightgray"), pack={'pady': 20})

        self.screen4_question = self.add_widget(Message(
            self.root, width=250, font=("Helvética", 12), bg=colors[3]))

        self.screen4_options = self.add_widget(Frame(self.root, width=300, bd=0))
        self.btn_style = ttk.Style()
        self.btn_style.configure(
            "MyButton.TButton", font=("Calibri Light", 10))

        self.screen4_option1 = self.add_widget(ttk.Button(
            self.screen4_options, text="", style="MyButton.TButton"), pack={'pady': 2})
        self.screen4_option2 = self.add_widget(ttk.Button(
            self.screen4_options, text="", style="MyButton.TButton"), pack={'pady': 2})
        self.screen4_option3 = self.add_widget(ttk.Button(
            self.screen4_options, text="", style="MyButton.TButton"), pack={'pady': 2})

        self.back_button = self.add_widget(Button(
            self.root, text="Volver", command=self.go_back), pack={'side': "bottom", 'pady': 10})

        self.current_game = Game()
        self.current_game.define_element("trivia", level=current_user.level)
        self.used_elements = []
        self.counter = 10
        self.root.after(1000, lambda: self.play())

    def play(self):
        self.elemento_elegido = self.current_game.choose()
        if self.elemento_elegido not in self.used_elements:
            self.used_elements.append(self.elemento_elegido)
            self.screen4_sentence.config(text=self.elemento_elegido[0])
            self.screen4_question.config(text=self.elemento_elegido[1])

            self.opciones = [2, 3, 4]
            rd.shuffle(self.opciones)

            self.screen4_option1.config(text=self.elemento_elegido[self.opciones[0]], state="!disabled")
            self.screen4_option2.config(text=self.elemento_elegido[self.opciones[1]], state="!disabled")
            self.screen4_option3.config(text=self.elemento_elegido[self.opciones[2]], state="!disabled")

            self.screen4_option1.bind("<Button-1>", self.evaluate)
            self.screen4_option2.bind("<Button-1>", self.evaluate)
            self.screen4_option3.bind("<Button-1>", self.evaluate)

    def evaluate(self, event):
        self.selected_index = event.widget["text"]
        self.screen4_option1.config(state="disabled")
        self.screen4_option2.config(state="disabled")
        self.screen4_option3.config(state="disabled")

        is_correct = self.selected_index == self.elemento_elegido[5]
        self.show_feedback(is_correct)
        if is_correct:
            current_user.give_stars(10)

        self.counter -= 1
        self.end_screen()

    def show_feedback(self, is_correct):
        if is_correct:
            message = f"¡Muy bien!\n\nTienes {current_user.publish_stars()}"
            bg_color = colors[0]
        else:
            message = "Intenta la próxima"
            bg_color = colors[3]

        self.screen4_notice = Frame(self.root, bg=bg_color)
        self.screen4_label = Label(self.screen4_notice, text=message, font=(14), bg=bg_color)
        self.screen4_label.pack()
        self.screen4_notice.pack(ipadx=10, ipady=30, expand=True, fill=X)
        self.root.after(2000, self.screen4_notice.destroy)


    def end_screen(self):
        if self.counter < 1:
            self.root.after(2000, self.go_back)
        else:
            self.root.after(2200, self.play)

    def go_back(self):
        self.clean()
        SecondScreen(self.root)


class Screen5(BaseScreen):
    def __init__(self, root):
        super().__init__(root)
        self.screen5_title = self.add_widget(Label(self.root, text="Completa el espacio con la palabra correcta:", font=(
            "Calibri", 12), bg=colors[1], fg="white"), pack={'fill': X})
        self.screen5_sentence = self.add_widget(Message(
            self.root, text="", width=250, font=("Comic Sans MS", 12), bg="lightgray"), pack={'pady': 20})

        self.screen5_options = self.add_widget(Frame(self.root, width=300, bd=0))
        self.btn_style = ttk.Style()
        self.btn_style.configure("MyButton.TButton", font=("Calibri Light", 10))

        self.screen5_option1 = self.add_widget(ttk.Button(
            self.screen5_options, text="", style="MyButton.TButton"), pack={'pady': 2})
        self.screen5_option2 = self.add_widget(ttk.Button(
            self.screen5_options, text="", style="MyButton.TButton"), pack={'pady': 2})
        self.screen5_option3 = self.add_widget(ttk.Button(
            self.screen5_options, text="", style="MyButton.TButton"), pack={'pady': 2})

        self.back_button = self.add_widget(Button(
            self.root, text="Volver", command=self.go_back), pack={'side': "bottom", 'pady': 10})

        self.current_game = Game()
        self.current_game.define_element("rellenar", level=current_user.level)
        self.used_elements = []
        self.counter = 10
        self.root.after(1000, lambda: self.play())

    def play(self):
        self.elemento_elegido = self.current_game.choose()
        if self.elemento_elegido not in self.used_elements:
            self.used_elements.append(self.elemento_elegido)
            self.screen5_sentence.config(text=self.elemento_elegido[0])

            self.opciones = [1, 2, 3]
            rd.shuffle(self.opciones)

            self.screen5_option1.config(text=self.elemento_elegido[self.opciones[0]], state="!disabled")
            self.screen5_option2.config(text=self.elemento_elegido[self.opciones[1]], state="!disabled")
            self.screen5_option3.config(text=self.elemento_elegido[self.opciones[2]], state="!disabled")

            self.screen5_option1.bind("<Button-1>", self.evaluate)
            self.screen5_option2.bind("<Button-1>", self.evaluate)
            self.screen5_option3.bind("<Button-1>", self.evaluate)

    def evaluate(self, event):
        self.selected_index = event.widget["text"]
        self.screen5_option1.config(state="disabled")
        self.screen5_option2.config(state="disabled")
        self.screen5_option3.config(state="disabled")

        is_correct = self.selected_index == self.elemento_elegido[4]
        self.show_feedback(is_correct)
        if is_correct:
            current_user.give_stars(10)

        self.counter -= 1
        self.end_screen()

    def show_feedback(self, is_correct):
        if is_correct:
            message = f"¡Muy bien!\n\nTienes {current_user.publish_stars()}"
            bg_color = colors[0]
        else:
            message = "Intenta la próxima"
            bg_color = colors[3]

        self.screen5_notice = Frame(self.root, bg=bg_color)
        self.screen5_label = Label(self.screen5_notice, text=message, font=(14), bg=bg_color)
        self.screen5_label.pack()
        self.screen5_notice.pack(ipadx=10, ipady=30, expand=True, fill=X)
        self.root.after(2000, self.screen5_notice.destroy)

    def end_screen(self):
        if self.counter < 1:
            self.root.after(2000, self.go_back)
        else:
            self.root.after(2200, self.play)

    def go_back(self):
        self.clean()
        SecondScreen(self.root)


if __name__ == "__main__":
    root = Tk()
    root.iconbitmap("assets/ico.ico")
    root.title("Palabrero")
    current_user = User()
    MainScreen(root)
    root.mainloop()
