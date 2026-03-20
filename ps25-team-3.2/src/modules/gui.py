import ctypes as ct
import random
import threading
import time

from mutagen.mp3 import MP3
from PIL import Image as PILImage, ImageTk
from pygame import mixer
from tkinter import *

class GUI:
    def __init__(self):
        mixer.init()

        self.talking = False
        self.booming = False
        self.coughing = False
        self.mouth_open = False

        # Window properties
        self.root = Tk()
        self.root.resizable(0,0)
        self.root.title("Lukify")
        self.root.iconbitmap("src/images/eye.ico")
        self.root.attributes("-transparentcolor", "#2c2c2c")
        self.root.configure(background="#2c2c2c")
        self.dark_title_bar(self.root)

        # center window
        x = int(self.root.winfo_screenwidth()/2-250)
        y= int(self.root.winfo_screenheight()/2-255)
        self.root.geometry(f'500x510+{x}+{y}')

        # bind actions
        self.root.protocol("WM_DELETE_WINDOW", self.close) # exit program on window close
        self.root.bind('<Return>', self.key_enter)

        # Create images
        self.luke_shut = PhotoImage(file="src/images/shut.png")
        self.luke_open = PhotoImage(file="src/images/open.png")
        self.left_eye = PhotoImage(file="src/images/lefteye.png")
        self.right_eye = PhotoImage(file="src/images/righteye.png")
        self.head_tilt = PhotoImage(file="src/images/tilt.png")
        self.boom1 = PhotoImage(file="src/images/lukeboom1.png")
        self.boom2 = PhotoImage(file="src/images/lukeboom2.png")
        self.cough_tilt = ImageTk.PhotoImage(PILImage.open("src/images/open.png").rotate(-10, expand=False))
        self.barf = ImageTk.PhotoImage(PILImage.open("src/images/lukeBarf.png").rotate(-10, expand=False))


        # Create GUI elements
        self.luke = Label(self.root, image=self.luke_shut, background="#2c2c2c")
        self.luke.place(x=0, y=10)

        self.menu_frame = Frame(self.root, width=500, height=40, background="black")
        self.menu_frame.place(x=0, y=0)

        self.dock_checked = BooleanVar()
        self.dock_check = Checkbutton(self.menu_frame, variable=self.dock_checked, background="black" , command=self.set_dock)
        self.dock_check.place(x=148, y=7)

        self.prompt_box = Entry(self.menu_frame, justify="center")
        self.prompt_box.insert(0, "Loading...")
        self.prompt_box.bind('<FocusIn>', self.focused)
        self.prompt_box.place(x=190, y=10)

        self.tip_button = Button(self.menu_frame, text="?", height=1, command=self.display_tips)
        self.tip_button.place(x=335, y=7)

        self.dock_label = Label(self.menu_frame, text="Dock", foreground="white", background="black")
        self.dock_label.place(x=115, y=9)

        # Tip frame
        self.tip_frame = Frame(self.root)

        self.tip1 = Label(self.tip_frame, text="Ask me about my secrets!").pack()
        self.tip2 = Label(self.tip_frame, text="Tell me your name").pack()
        self.tip3 = Label(self.tip_frame, text="Inquire me about My Little Pony (please)").pack()
        self.tip4 = Label(self.tip_frame, text="I know some good tips if you need help!").pack()

        self.root.update()

    def ai_loaded(self, assistant, engine):
        """
        Sets the assistant and tts engine then starts
        all random events

        Args:
            assistant: a trained chatbot -> ChatbotAssistant()
            engine: pyttsx3 engine -> pyttsx3.innit()
        """
        self.assistant = assistant
        self.engine = engine

        self.prompt_box.delete(0, END)
        self.prompt_box.insert(0, "Prompt Here")
        
        # Start Events
        self.root.after(random.randrange(3000,10000), self.blink)
        self.root.after(random.randint(2000, 5000), self.tilt_head)
        self.root.after(random.randint(5000, 10000), self.cough)

        self.root.mainloop()

    def dark_title_bar(self, window):
        """
        MORE INFO:
        https://learn.microsoft.com/en-us/windows/win32/api/dwmapi/ne-dwmapi-dwmwindowattribute
        """
        window.update()
        DWMWA_USE_IMMERSIVE_DARK_MODE = 20
        set_window_attribute = ct.windll.dwmapi.DwmSetWindowAttribute
        get_parent = ct.windll.user32.GetParent
        hwnd = get_parent(window.winfo_id())
        rendering_policy = DWMWA_USE_IMMERSIVE_DARK_MODE
        value = 2
        value = ct.c_int(value)
        set_window_attribute(hwnd, rendering_policy, ct.byref(value),
                            ct.sizeof(value))
        
    def close(self):
        """
        Closes the program and pygame.mixer
        """
        mixer.quit()
        self.root.destroy()
        exit()

    def key_enter(self, event):
        """
        Calls ask() when the enter key is pressed
        and passes in the current prompt box text
        """
        self.ask(self.prompt_box.get())
        self.prompt_box.delete(0, END)

    def focused(self, event):
        """
        Sets the prompt box to be empty when clicked
        """
        self.prompt_box.delete(0, END)

    def set_dock(self):
        """
        Sets whether the window stays ontop
        """
        self.root.attributes("-topmost", self.dock_checked.get())

    def display_tips(self):
        """
        Either places the tip frame 
        or removes it from view
        """
        if self.tip_frame.winfo_ismapped():
            self.tip_frame.place_forget()
        else:
            self.tip_frame.place(x=0, y=0)

    def get_audio_length(self, path):
        """
        Returns the length of a audiofile
        
        Args:
            path: a path to an audiofile
        
        Return:
            length in seconds -> float
        """
        audio = MP3(path)
        return audio.info.length
    
    def set_booming(self, value):
        """
        Sets the value of booming
        
        Args:
            value: A true or false value -> bool"""
        self.booming = value
            
    def speak(self, message):
        self.engine.say(message)
        self.engine.runAndWait()
        self.talking = False

    def ask(self, prompt):
        """
        Gets AI response based on a prompt and determines
        whether to play an audio file or use pyttsx3.
        
        Args:
            prompt: A string -> str
        """
        if prompt.lower() == 'quit':
            self.root.after(3000, self.set_booming, True)
            mixer.music.load("src/sounds/Booms.wav")
            mixer.music.play()
            self.root.after(500, self.update_luke)
            self.root.after(7500, self.close)
        else:
            assistant_message = self.assistant.process_message(prompt)
            audiofile = ""
            for char in assistant_message:
                if char.isdigit():
                    audiofile += char
            if len(audiofile) > 0:
                print(assistant_message[:-len(audiofile)])
                mixer.music.load(f"src/sounds/{audiofile}.wav")
                mixer.music.play()
                self.update_luke()
            else:
                print(assistant_message)
                self.talking = True
                self.update_luke()

                tts_thread = threading.Thread(target=self.speak, args=(assistant_message,))
                tts_thread.start()

    def update_luke(self):
        """
        Sets Luke's mouth to alternate between open 
        and closed so long as he is talking.
        """
        if not self.booming:
            if mixer.music.get_busy() or self.talking:
                if self.mouth_open:
                    self.luke.config(image=self.luke_shut)
                else:
                    self.luke.config(image=self.luke_open)
                self.mouth_open = not self.mouth_open
                self.root.after(150, self.update_luke)
            else:
                self.luke.config(image=self.luke_shut)
        else:
            if mixer.music.get_busy() or self.talking:
                if self.mouth_open:
                    self.luke.config(image=self.boom1)
                else:
                    self.luke.config(image=self.boom2)
                self.mouth_open = not self.mouth_open
                self.root.after(400, self.update_luke)
            else:
                self.luke.config(image=self.boom1)

    def reset_luke(self, img):
        """
        Sets the image of luke.
        
        Args: 
            img: A PhotoImage
        """
        self.luke.config(image=img)
        self.coughing = False

    def blink(self):
        """
        Makes Luke blink at random intervals.
        """
        if not self.talking and not self.booming and not self.coughing:
            num = random.randint(1,2)
            self.luke.config(image=self.left_eye) if num == 1 else self.luke.config(image=self.right_eye)
            self.root.after(random.randrange(10, 75), self.reset_luke, self.luke_shut)
        self.root.after(random.randrange(3000,10000), self.blink)


    def tilt_head(self):
        """
        Makes Luke tilt his head at random intervals.
        """
        if not self.booming and not self.coughing:
            self.luke.config(image=self.head_tilt)
            num = random.randint(10, 50)
            self.root.after(num, self.reset_luke, self.luke_shut)
            self.root.after(random.randint(3000, 5000), self.tilt_head)

    def cough(self):
        """
        Makes Luke cough at random intervals.
        (and vomit possibly)
        """
        if not mixer.music.get_busy():
            self.coughing = True
            self.luke.config(image=self.cough_tilt)
            if random.randint(1, 7) == 7:
                path = f"src/sounds/coughvomit.mp3"
                mixer.music.load(path)
                self.root.after(int(self.get_audio_length(path)*1000), self.reset_luke, self.luke_shut)
                self.root.after(7500, self.reset_luke, self.barf)
                mixer.music.play()
            else:
                path = f"src/sounds/cough{random.randint(1,2)}.mp3"
                mixer.music.load(path)
                self.root.after(int(self.get_audio_length(path)*1000), self.reset_luke, self.luke_shut)
                mixer.music.play()
        self.root.after(random.randint(10000, 20000), self.cough)