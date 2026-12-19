import customtkinter
import vlc
import tempfile
import tkinter
import time

class Screen(tkinter.Frame):
    def __init__(self, master, media):
        super().__init__(master)

        self.temp = tempfile.NamedTemporaryFile()
        self.temp.write(media)
        self.temp.seek(0)

        self.instance = vlc.Instance()
        self.player = self.instance.media_player_new()
        self.media = self.instance.media_new(self.temp.name)
        self.player.set_media(self.media)

        self.player.set_xwindow(self.winfo_id()) # for x11 only
        self.player.play()
