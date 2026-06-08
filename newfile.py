import tkinter as tk
from tkinter import messagebox
import sqlite3

# Подключение к базе данных
conn = sqlite3.connect("zabonpro.db")
cursor = conn.cursor()
cursor.execute("""CREATE TABLE IF NOT EXISTS tests 
                  (id INTEGER PRIMARY KEY, lang TEXT, question TEXT, answer TEXT)""")
conn.commit()

class ZabonPro:
    def __init__(self, root):
        self.root = root
        self.root.title("ZabonPro")
        self.root.geometry("300x200")
        
        self.label = tk.Label(root, text="Выберите язык", font=("Arial", 14))
        self.label.pack(pady=20)
        
        self.btn_eng = tk.Button(root, text="English", command=lambda: self.start_test("English"))
        self.btn_eng.pack()
        
        self.btn_chi = tk.Button(root, text="Chinese", command=lambda: self.start_test("Chinese"))
        self.btn_chi.pack()

    def start_test(self, lang):
        self.btn_eng.pack_forget()
        self.btn_chi.pack_forget()
        
        cursor.execute("SELECT question, answer FROM tests WHERE lang=? ORDER BY RANDOM() LIMIT 1", (lang,))
        row = cursor.fetchone()
        
        if row:
            self.label.config(text=f"Вопрос: {row[0]}")
            self.answer_btn = tk.Button(self.root, text="Показать ответ", 
                                        command=lambda: messagebox.showinfo("Ответ", row[1]))
            self.answer_btn.pack(pady=20)
        else:
            self.label.config(text="В базе нет вопросов")
            # Кнопка возврата, если база пуста
            tk.Button(self.root, text="Назад", command=self.restart).pack()

    def restart(self):
        self.root.destroy()
        main()

def main():
    root = tk.Tk()
    app = ZabonPro(root)
    root.mainloop()

if __name__ == "__main__":
    main()
    def start_test(self, lang):
        self.btn_eng.pack_forget()
        self.btn_chi.pack_forget()
        
        cursor.execute("SELECT question, answer FROM tests WHERE lang=? ORDER BY RANDOM() LIMIT 1", (lang,))
        row = cursor.fetchone()
        
        if row:
            self.label.config(text=f"Вопрос: {row[0]}")
            self.answer_btn = tk.Button(self.root, text="Показать ответ", 
                                        command=lambda: messagebox.showinfo("Ответ", row[1]))
            self.answer_btn.pack(pady=20)
        else:
            self.label.config(text="В базе нет вопросов")
            tk.Button(self.root, text="Назад", command=self.restart).pack()

    def restart(self):
        self.root.destroy()
        main()

def main():
    root = tk.Tk()
    app = ZabonPro(root)
    root.mainloop()

if __name__ == "__main__":
    main()

