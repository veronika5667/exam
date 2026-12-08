import mysql.connector
from mysql.connector import Error
import tkinter as tk
from tkinter import messagebox


class Database:
    def __init__(self):
        self.config = {
            "host": "localhost",
            "database": "texnosfera",
            "user": "root",
            "password": ""
        }
        self.connection = None
        self.connect()

    def connect(self):
        try:
            self.connection = mysql.connector.connect(**self.config)
            if self.connection.is_connected():
                print("Connected to MySQL database")
        except Error as e:
            messagebox.showerror("Ошибка БД", e)

    def fetch_all(self, query, params=None):
        cursor = self.connection.cursor(dictionary=True)
        try:
            cursor.execute(query, params or ())
            return cursor.fetchall()
        except Error as e:
            messagebox.showerror("Ошибка БД", e)
            return []
        finally:
            cursor.close()


class TechnoSphereApp:
    def __init__(self, root):
        self.root = root
        self.root.title("ТехноСфера")
        self.root.geometry("1000x700")
        self.root.configure(bg="white")

        self.current_user = None
        self.db = Database()
        self.show_login_window()

    def show_login_window(self):
        self.clear_window()

        login_frame = tk.Frame(self.root, bg="white")
        login_frame.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(login_frame, text="ТехноСфера",
                 font=("Calibri", 24, "bold"),
                 bg="white", fg="blue").pack(pady=(0, 4))

        tk.Label(login_frame, text="Вход",
                 font=("Calibri", 20),
                 bg="white", fg="black").pack(pady=(0, 20))

        tk.Label(login_frame, text="Логин",
                 font=("Calibri", 12),
                 bg="white").pack(anchor="w")

        self.login_entry = tk.Entry(login_frame, font=("Calibri", 12),
                                    width=30, relief="flat", bg="#D2F6E7")
        self.login_entry.pack(pady=5, ipady=6)
        self.login_entry.bind("<Return>", lambda e: self.login())

        tk.Button(login_frame, text="Войти",
                  font=("Calibri", 12), width=20,
                  bg="#D2F6E7", fg="black",
                  command=self.login).pack(pady=20, ipady=4)

    def login(self):
        login_input = self.login_entry.get().strip()
        if not login_input:
            messagebox.showwarning("Внимание", "Пожалуйста, введите логин")
            return

        query = """
            SELECT id, last_name, first_name, middle_name, login
            FROM users
            WHERE login = %s
        """
        user = self.db.fetch_all(query, (login_input,))

        if user:
            self.current_user = user[0]
            messagebox.showinfo(
                "Успешный вход",
                f"Добро пожаловать, {self.current_user['last_name']} "
                f"{self.current_user['first_name']}!\n"
            )
            self.show_main_window()
        else:
            messagebox.showerror("Ошибка авторизации",
                                 "Пользователь с таким логином не найден")

    def show_main_window(self):
        self.clear_window()

        header = tk.Frame(self.root, bg="#D2F6E7", height=60)
        header.pack(fill="x")

        tk.Label(header,
                 text=f"Каталог — {self.current_user['last_name']} "
                      f"{self.current_user['first_name']} ",
                 font=("Calibri", 14, "bold"),
                 bg="#D2F6E7", fg="black").pack(side="left", padx=20, pady=15)

    def logout(self):
        self.current_user = None
        self.show_login_window()

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()


root = tk.Tk()
app = TechnoSphereApp(root)
root.mainloop()