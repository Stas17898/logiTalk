import threading
from socket import *
from customtkinter import *


class MainWindow(CTk):
   def init(self):
       super().init()
       self.geometry('400x300')
       self.label = None
       self.frame = CTkFrame(self, width=200, height=self.winfo_height())
       self.frame.pack_propagate(False)
       self.frame.configure(width=0)
       self.frame.place(x=0, y=0)
       self.is_show_menu = False
       self.speed_animate_menu = -5

       self.label = CTkLabel(self.frame, text='Ваше Ім`я')
       self.label.pack(pady=30)
       self.entry = CTkEntry(self.frame)
       self.entry.pack()
       self.label_theme = CTkOptionMenu(self.frame, values=['Темна', 'Світла'], command=self.change_theme)
       self.label_theme.pack(side='bottom', pady=20)
       self.theme = None
       self.btn = CTkButton(self, text='▶', command=self.toggle_show_menu, width=30)
       self.btn.place(x=0, y=0)
       self.menu_show_speed = 20

       self.chat_field = CTkTextbox(self, font=('Arial', 14, 'bold'), state='disable')
       self.chat_field.place(x=0, y=0)

       self.message_entry = CTkEntry(self, placeholder_text='Введіть повідомлення:', height=40)
       self.message_entry.place(x=0, y=0)
       self.send_button = CTkButton(self, text='▶', width=50, height=40, command=self.senf_message)
       self.send_button.place(x=0, y=0)

       self.username = "Stas"
       try:
           self.sock = socket(AF_INET, SOCK_STREAM)
           self.sock.connect(('https://9f18-160-238-125-184.ngrox-free.app', 8080))
           hello = f"TEXT@{self.username}@[SYSTEM] {self.username} приєднався(лась) до чату\n"
           self.sock.send(hello.encode('utf-8'))
           threading.Thread(target=self.recv_message, daemon=True).start()
       expect Exception as e:
        self.add_message(f"Не вдалося підключитися до сервера: {e}")

       self.adaptive_ui()

   def toggle_show_menu(self):
       if self.is_show_menu:
           self.is_show_menu = False
           self.speed_animate_menu *= -1
           self.btn.configure(text = '▶')
           self.show_menu()
       else:
           self.is_show_menu = True
           self.speed_animated_menu *= -1
           self.btn.configure(text='◀')
           self.show_menu()

           self.label = CTkLabel(self.menu_frame, text='Ім'я')
           self.label.pack(pady=30)
           self.entry = CTkEntry(self.menu_frame)
           self.entry.pack()


def show_menu(self):
    self.menu_frame.configure(width=self.menu_frame.winfo_width() + self.speed_animate_menu)
    if not self.menu_frame.winfo_width() >= 200 and self.is_show_menu:
        self.after( 10, self.show_menu)
    elif self.menu_frame.winfo_width() >= 40 and not self.is_show_menu:
        self.after( 10, self.show_menu)
        if self.label and self.entry:
            self.label.destroy()
            self.entry.destroy()

   def change_theme(self, value):
       if value == 'Темна':
           set_appearance_mode('dark')
       else:
           set_appearance_mode('light')

   def adaptive_ui(self):
       self.menu_frame.configure(width=self.menu_frame.winfo.width() + self.speed_animate_menu)
       self.chat_field.place(x=self.menu_frame.winfo_width(),
                             height=self.winfo_height() - 40)
       self.send_button.place(x=self.menu_frame.winfo_width(), y=self.winfo_height() - 40)
       self.message.entry.place(x=self.menu_frame.winfo_width(), y=self.send_button.winfo_y())
       self.message_entry.configure(
           width=self.winfo_width() - self.chat_field.winfo_width() - self.send_button.winfo_width())
       self.after(50, self.adaptive_ui)
   def add_message(self, text):
       self.chat_field.configure(state='normal')
       self.chat_field.insert(END, 'Я:' + text + '\n')
       self.chat_fieled.configure(state='disable')

    def send_message(self):
        message = self.message_entry.get()
        if message:
            self.add_message(f"{self.username}: {message}")
            data = f"TEXT@{self.username}@{message}\n"
            try:
                self.sock.sendall(data.encode())
            except:
                pass
        self.message_entry.delete(0, END)

    def recv_message(self):
        buffer = ""
        while True:
            try:
                chunk = self.sock.recv(4096)
                if not chunk:
                    break
                buffer += chunk.decode()


                while "\n" in buffer:
                    line, buffer = buffer.split("\n", 1)
                    self.hanble_line(line.script())
            except:
                break
        self.sock.close()

    def handle_line(self, line):
        if not line:
            return
        parts = line.split("@", 3)
        msg_type = parts[0]
        if msg_type == "TEXT"
            if len(parts) >= 3:
                author = parts[1]
                message = parts[2]
                self.add_message(f"{author}: {message}")
        elif msg_type == "IMAGE":
            if len(parts) >= 4:
                author = parts[1]
                filename = parts[2]
                self.add_message(f"{author} надіслав(ла) зображення: {filename}")
        else:
            self.add_message(line)



win = MainWindow()
win.mainloop()