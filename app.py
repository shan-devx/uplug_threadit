import customtkinter
import os
import signal
from tkinter import filedialog

import multimedia

password = str() # !!! rn it's not encrypted

class Auth(customtkinter.CTkToplevel):
    def __init__(self, master, user):
        super().__init__(master)

        self.user = user

        self.title("auth")
        self.transient(master)
        self.geometry("300x150")
        self.resizable(False, False)
        self.grid_columnconfigure(0, weight=1)

        self.password_entry = customtkinter.CTkEntry(self, show="*", placeholder_text="password")
        self.password_entry.grid(row=0, column=0, pady=25)
        self.password_entry.bind("<Return>", lambda event: self.login())
        self.password_entry.focus_set()

        self.button = customtkinter.CTkButton(self, text="authenticate", command=self.login)
        self.button.grid(row=1, column=0, padx=20, sticky="ew")

    def login(self):
        global password
        password = self.password_entry.get() # will not be required in future releases of library
        if self.user.ok == 0:
            self.user.init_user(password)
        self.password_entry.delete(0, "end")
        self.destroy()

class FeedFrame(customtkinter.CTkScrollableFrame):
    def __init__(self, master, payload):
        super().__init__(master)

        self.master = master
        self.payload_count = 0

        payload.set_on_payload(self.on_payload)
        def _on_payload(msg):
            self.on_payload(msg.buffer(), msg.user_name())
        payload.set_on_payload(_on_payload)
    
    def on_payload(self, data, username):
        if len(data) <= 1:
            print("bad data")
            return

        block = customtkinter.CTkFrame(self)
        block.grid(row=self.payload_count, column=0, sticky="ew")

        username_label = customtkinter.CTkLabel(block, text=username, height=0, 
            text_color=customtkinter.ThemeManager.theme["CTkButton"]["fg_color"])
        username_label.grid(row=0, column=0, pady=0, sticky="w")

        msg_type = data[0]
        if msg_type == ord(b"t") or msg_type == "t":
            if msg_type == ord(b"t"):
                message = "".join(map(chr, data[1:]))
            else:
                message = data[1:]
            msg_label = customtkinter.CTkLabel(block, text=message, height=0)
            msg_label.grid(row=1, column=0,pady=(0, 10), sticky="w")
        elif msg_type == ord(b"v"):
            screen = multimedia.Screen(block, bytes(data[1:]))
            screen.grid(row=1, column=0, pady=(5, 10), sticky="nsew")
            screen.bind("<Button-1>", screen.toggle_play)
            block.grid_columnconfigure(0, weight=1)
            block.grid_rowconfigure(1, weight=1, minsize=200)

            vol_slider = customtkinter.CTkSlider(block, 
                from_=0, to=100, command=screen.set_vol)
            vol_slider.set(100)
            vol_slider.grid(row=2, column=0, pady=(0, 5))
        else:
            # shouldn't encounter this
            print("problem in payload")

        self.payload_count += 1

class MsgFrame(customtkinter.CTkFrame):
    def __init__(self, master, on_payload, payload, close):
        super().__init__(master)

        self.on_payload = on_payload
        self.payload = payload
        self.close = close

        self.grid_columnconfigure(0, weight=1)

        self.entry = customtkinter.CTkEntry(self, placeholder_text="message")
        self.entry.grid(row=0, column=0, padx=(0, 10), sticky="ew")
        self.entry.bind("<Return>", lambda event: self.post())
        
        self.media_file_location = ()
        self.media_button = customtkinter.CTkButton(self, text="Media", command=self.askf)
        self.media_button.grid(row=0, column=1, padx=(0,5))

        self.send_button = customtkinter.CTkButton(self, text="Send", command=self.post)
        self.send_button.grid(row=0, column=2)

    def askf(self):
        filetypes = (
            ("Audio files", "*.mp3", "*.flac", "*.ogg"),
            ("Video files", "*.mp4", "*.mov"),
            ("Image files", "*.png", "*.jpeg", "*.jpg"),
            ("All files", "*"),
        )
        self.media_file_location = filedialog.askopenfilename(filetypes=(("")))
        if self.media_file_location != ():
            self.post()

    def post(self):
        if self.media_file_location == ():
            msg = "t" + self.entry.get().strip()
            if msg:
                self.on_payload(msg, "you")
                if self.payload.post(msg, password) != 0:
                    # !!! FIX THIS IN v0.2(p2p_uplug)
                    print("password is wrong")
                    self.close()
                self.entry.delete(0, "end")
        else:
            msg = b"v" + open(self.media_file_location, "rb").read()
            self.on_payload(msg, "you")
            if self.payload.post(msg, password) != 0:
                print("password is wrong")
                self.close()
            self.media_file_location = ()

class App(customtkinter.CTk):
    def __init__(self, db, user, payload):
        super().__init__()

        customtkinter.set_default_color_theme("green")

        self.title("uplug_threadit")
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)
        self.protocol("WM_DELETE_WINDOW", self.close)

        auth_window = Auth(self, user)
        auth_window.protocol("WM_DELETE_WINDOW", self.close)

        self.feed_frame = FeedFrame(self, payload)
        self.feed_frame.grid(column=0, row=0, padx=10, pady=10, sticky="nsew")
        db.load()

        self.msg_frame = MsgFrame(self, self.feed_frame.on_payload, payload, self.close)
        self.msg_frame.grid(column=0, row=1, padx=10, pady=10, sticky = "ew")

    def close(self):
        multimedia.Screen.kill_all()
        os.kill(os.getpid(), signal.SIGINT)
