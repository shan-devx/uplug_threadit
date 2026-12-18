import customtkinter
import vlc
import os
import ctypes
import io

# heavy refrenced from github.com/oaubert/python-vlc/blob/master/examples/play_buffer.py
@vlc.CallbackDecorators.MediaOpenCb
def media_open_cb(opaque, data_pointer, size_pointer):
    data_pointer.contents.value = opaque
    size_pointer.value = (1 << 63) - 1
    return 0
@vlc.CallbackDecorators.MediaReadCb
def media_read_cb(opaque, buffer, length):
    stream_provider = ctypes.cast(opaque, ctypes.POINTER(ctypes.py_object)).contents.value
    new_data = stream_provider.read(length)
    bytes_read = len(new_data)
    if bytes_read > 0:
        buffer_array = ctypes.cast(buffer, ctypes.POINTER(ctypes.c_char * bytes_read))
        for index, b in enumerate(new_data):
            buffer_array.contents[index] = ctypes.c_char(b)
    return bytes_read
@vlc.CallbackDecorators.MediaSeekCb
def media_seek_cb(opaque, offset):
#    stream_provider = ctypes.cast(opaque, ctypes.POINTER(ctypes.py_object)).contents.value
#    stream_provider.seek(offset)
    return 0
@vlc.CallbackDecorators.MediaCloseCb
def media_close_cb(opaque):
    print ("!!multimedi.py:closed")
    # shouldn't be need for now

class Screen(customtkinter.CTkFrame):
    def __init__(self, media):
#        super().__init__(master)

        self.stream = io.BytesIO(media)
        self.stream_obj = ctypes.py_object(self.stream)
        self.stream_ptr = ctypes.cast(
            ctypes.pointer(self.stream_obj),
            ctypes.c_void_p
        )
        instance = vlc.Instance()

        self.media = instance.media_new_callbacks(
            media_open_cb,
            media_read_cb,
            media_seek_cb,
            media_close_cb,
            self.stream_ptr)

        self.player = self.media.player_new_from_media()

    def play(self):
        self.player.play()

with open("a.mp4", "rb") as file:
    data = file.read()
s = Screen(data)
s.play()
