import customtkinter
import vlc
import tempfile
import tkinter
import time

screen_list = []

class Screen(tkinter.Frame):
    def __init__(self, master, media):
        super().__init__(master)

        self.set_mute = True

        self.temp = tempfile.NamedTemporaryFile()
        self.temp.write(media)
        self.temp.seek(0)

        self.instance = vlc.Instance()
        self.player = self.instance.media_player_new()
        self.media = self.instance.media_new(self.temp.name)
        self.media.add_option("input-repeat=67")
        self.player.set_media(self.media)

        self.after(100, self.start)

    def start(self):
        self.player.set_xwindow(self.winfo_id()) # for x11 only
        self.player.play()

        screen_list.append(self)

    def toggle_mute(self, event):
        self.set_mute = not self.set_mute
        self.player.audio_set_mute(self.set_mute)

    @staticmethod
    def kill_all():
        for s in screen_list:
            s.player.stop()
