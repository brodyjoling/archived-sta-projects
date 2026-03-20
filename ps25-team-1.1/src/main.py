from tkinter import *
from PIL import ImageTk, Image
import tkinter.font as tkFont
import math
import pygame

class MinionClicker:
    multby = 1

    def times1(self):
        self.multby = 1
        self.bob_lbl.config(text= self.bob_button_value)
        self.sad_lbl.config(text= self.sad_minion_button_value)
        self.kevin_lbl.config(text= self.kevin_button_value)
        self.stuart_lbl.config(text= self.stuart_button_value)
        self.btGru_lbl.config(text= self.btGru_value)
        self.btAgnes_lbl.config(text= self.btAgnes_value)
        self.btEdith_lbl.config(text= self.btEdith_value)
        self.btMargo_lbl.config(text= self.btMargo_value)

    def times10(self):
        self.multby = 10
        self.bob_lbl.config(text= self.bob_button_value * round(1.5 ** 10))
        self.sad_lbl.config(text= self.sad_minion_button_value * round(1.5 ** 10))
        self.kevin_lbl.config(text= self.kevin_button_value * round(1.5 ** 10))
        self.stuart_lbl.config(text= self.stuart_button_value * round(1.5 ** 10))
        self.btGru_lbl.config(text= self.btGru_value * round(1.5 ** 10))
        self.btAgnes_lbl.config(text= self.btAgnes_value * round(1.5 ** 10))
        self.btEdith_lbl.config(text= self.btEdith_value * round(1.5 ** 10))
        self.btMargo_lbl.config(text= self.btMargo_value * round(1.5 ** 10))

    def times20(self):
        self.multby = 20
        self.bob_lbl.config(text= self.bob_button_value * round(1.5 ** 20))
        self.sad_lbl.config(text= self.sad_minion_button_value * round(1.5 ** 20))
        self.kevin_lbl.config(text= self.kevin_button_value * round(1.5 ** 20))
        self.stuart_lbl.config(text= self.stuart_button_value * round(1.5 ** 20))
        self.btGru_lbl.config(text= self.btGru_value * round(1.5 ** 20))
        self.btAgnes_lbl.config(text= self.btAgnes_value * round(1.5 ** 20))
        self.btEdith_lbl.config(text= self.btEdith_value * round(1.5 ** 20))
        self.btMargo_lbl.config(text= self.btMargo_value * round(1.5 ** 20))

# Increases price of 1st upgrade row and updates bob
    def upgrade_button_clicked(self, cost, increment, name):
        if(self.multby == 1 and self.clicks >= cost):
            self.play_sound(self.bob_sound)
            self.clicks -= cost
            self.click_label.config(text="Total Minions: " + str(math.trunc(self.clicks)))
            self.mpc += increment
            
            setattr(self, name, round((cost * 1.5)))
            self.mpc_label.config(text="Minions Per Click: " + str(self.mpc))
            self.bob_lbl.config(text =math.trunc(self.bob_button_value))
            self.sad_lbl.config(text=math.trunc(self.sad_minion_button_value))
            self.kevin_lbl.config(text=math.trunc(self.kevin_button_value))
            self.stuart_lbl.config(text=math.trunc(self.stuart_button_value))
            
            if self.bob_button_value > 1000:
                self.bob_button.config(image=self.images["bob3_image"])
            elif self.bob_button_value > 50:
                self.bob_button.config(image=self.images["bob2_image"])
            else:
                self.bob_button.config(image=self.images["bob1_image"])
                
        elif(self.clicks >= cost * (1.5 ** self.multby)):
            self.play_sound(self.bob_sound)
            self.clicks -= cost * (1.5 ** self.multby)
            self.click_label.config(text="Total Minions: " + str(math.trunc(self.clicks)))
            self.mpc += increment * self.multby
        
            setattr(self, name, round((cost * (1.5 ** self.multby))))
            self.mpc_label.config(text="Minions Per Click: " + str(self.mpc))
            self.bob_lbl.config(text =math.trunc(self.bob_button_value * round(1.5 ** self.multby)))
            self.sad_lbl.config(text=math.trunc(self.sad_minion_button_value * round(1.5 ** self.multby)))
            self.kevin_lbl.config(text=math.trunc(self.kevin_button_value * round(1.5 ** self.multby)))
            self.stuart_lbl.config(text=math.trunc(self.stuart_button_value * round(1.5 ** self.multby)))
        
            if self.bob_button_value > 1000:
                self.bob_button.config(image=self.images["bob3_image"])
            elif self.bob_button_value > 50:
                self.bob_button.config(image=self.images["bob2_image"])
            else:
                self.bob_button.config(image=self.images["bob1_image"])

            


# Increases price of 2nd upgrade row and updates gru
    def row2_button_clicked(self, cost, increment, name):
        
        if (self.multby == 1 and self.clicks >= cost):
            self.clicks -= cost
            self.click_label.config(text="Total Minions: " + str(math.trunc(self.clicks)))
            self.mps += increment    

            setattr(self, name, round(cost * 1.5))

            self.mps_label.config(text="Minions Per Second: " + str(self.mps))
            self.btGru_lbl.config(text=math.trunc(self.btGru_value))
            self.btAgnes_lbl.config(text=math.trunc(self.btAgnes_value))
            self.btEdith_lbl.config(text=math.trunc(self.btEdith_value))
            self.btMargo_lbl.config(text=math.trunc(self.btMargo_value))

            if self.btGru_value > 1000:
                self.btGru.config(image=self.images["gru3_image"])
            elif self.btGru_value > 100:
                self.btGru.config(image=self.images["gru2_image"])
            else:
                self.btGru.config(image=self.images["gru1_image"])

        elif(self.clicks >= cost * (1.5 ** self.multby)):
            self.clicks -= cost * (1.5 ** self.multby)
            self.click_label.config(text="Total Minions: " + str(math.trunc(self.clicks)))
            self.mpc += increment * self.multby
        
            setattr(self, name, round((cost * (1.5 ** self.multby))))
            
            self.mps_label.config(text="Minions Per Second: " + str(self.mps))
            self.btGru_lbl.config(text=math.trunc(self.btGru_value * round(1.5 ** self.multby)))
            self.btAgnes_lbl.config(text=math.trunc(self.btAgnes_value * round(1.5 ** self.multby)))
            self.btEdith_lbl.config(text=math.trunc(self.btEdith_value * round(1.5 ** self.multby)))
            self.btMargo_lbl.config(text=math.trunc(self.btMargo_value * round(1.5 ** self.multby)))

            if self.btGru_value > 1000:
                self.btGru.config(image=self.images["gru3_image"])
            elif self.btGru_value > 100:
                self.btGru.config(image=self.images["gru2_image"])
            else:
                self.btGru.config(image=self.images["gru1_image"])

    

# Adds mps to total minions every second
    def update_mps(self):
        global window
        self.clicks += self.mps
        self.click_label.config(text="Total Minions: " + str(math.trunc(self.clicks)))
        window.after(1000, self.update_mps)
        

# Adds mpc to total minions, also changes main button
    def add_click(self):
        if self.clicks == 0:
            self.otto_button.config(image=self.otto_image)
        self.clicks += self.mpc
        self.click_label.config(text="Total Minions: " + str(math.trunc(self.clicks)))
        self.play_sound(self.banana_sound)

        self.otto_image = ImageTk.PhotoImage(Image.open("src/images/ottoposter.png").resize((self.otto_image.width()+1,200)))
        self.otto_button.config(image=self.otto_image)


    def play_sound(self, sound):
        try:
            pygame.mixer.music.load(sound)
            pygame.mixer.music.play()
        except Exception as e:
            print("couldnt find sound")



# Resets upgrades and minions per second
    def reset(self):
        print("reset...")
        self.mps = 0
        self.clicks = 0
        self.click_label.config(text="Total Minions: " + str(math.trunc(self.clicks)))
        self.mpc_label.config(text="Minions Per Click: " + str(self.mpc))
        self.mps_label.config(text="Minions Per Second: " + str(self.mps))

        self.bob_button_value = 1
        self.bob_lbl.config(text=self.bob_button_value)

        self.sad_minion_button_value = 2
        self.sad_lbl.config(text=self.sad_minion_button_value)

        self.kevin_button_value = 5
        self.kevin_lbl.config(text=self.kevin_button_value)

        self.stuart_button_value = 10
        self.stuart_lbl.config(text=self.stuart_button_value)

        self.btGru_value = 20
        self.btGru_lbl.config(text=self.btGru_value)

        self.btAgnes_value = 50
        self.btAgnes_lbl.config(text=self.btAgnes_value)

        self.btEdith_value = 100
        self.btEdith_lbl.config(text=self.btEdith_value)

        self.btMargo_value = 200
        self.btMargo_lbl.config(text=self.btMargo_value)
        


# Activates when bank heist bought to rebirth and x2 your mpc
    def start_bank_heist(self):
        if self.clicks >= self.bank_heist_value:
            self.mpc_heist *= 2
            self.mpc = self.mpc_heist
            self.reset()
            print("You started a bank heist! Now you get 2x mpc!")
            self.bob_button.config(image=self.images["bob1_image"])
            self.btGru.config(image=self.images["gru1_image"])


        
# Activates when moon heist bought to rebirth and x5 your mpc
    def start_moon_heist(self):
        if self.clicks >= self.moon_heist_value:
            self.play_sound(self.moon_sound)
            self.mpc_heist *= 5
            self.mpc = self.mpc_heist
            self.reset()
            print("You stole the moon! Now you get 5x mpc!")
            self.bob_button.config(image=self.images["bob1_image"])
            self.btGru.config(image=self.images["gru1_image"])



# Main loop
    def __init__(self):
        global window
        window = Tk()
        window.title("Minion Clicker")
        window.geometry("550x750")
        window.resizable(False, False)
        window.iconphoto(False, ImageTk.PhotoImage(Image.open("src//images//icon.png")))

        self.clicks = 0
        self.mpc = 1
        self.mpc_heist = 1
        self.mps = 0

    # Fonts and Colors
        bold_font = tkFont.Font(size=10, weight="bold")
        bg = "#efd44b"

    # Images
        self.otto_image = ImageTk.PhotoImage(Image.open("src/images/ottoposter.png").resize((300,200)))
        self.images = {
    "allow_image": ImageTk.PhotoImage(Image.open("src/images/allow.png").resize((400, 200))),
    "bob1_image": ImageTk.PhotoImage(Image.open("src/images/bobstage1.png").resize((125, 100))),
    "bob2_image": ImageTk.PhotoImage(Image.open("src/images/bobstage2.png").resize((125, 100))),
    "bob3_image": ImageTk.PhotoImage(Image.open("src/images/bobstage3.png").resize((125, 100))),
    "sad_image": ImageTk.PhotoImage(Image.open("src/images/minion guy.png").resize((125, 100))),
    "kevin_image": ImageTk.PhotoImage(Image.open("src/images/kevin.png").resize((125, 100))),
    "stuart_image": ImageTk.PhotoImage(Image.open("src/images/stuart.png").resize((125, 100))),
    "gru1_image": ImageTk.PhotoImage(Image.open("src/Images/grustage1.png").resize((125, 125))),
    "gru2_image": ImageTk.PhotoImage(Image.open("src/Images/grustage2.png").resize((125, 125))),
    "gru3_image": ImageTk.PhotoImage(Image.open("src/Images/grustage3.png").resize((125, 125))),
    "agnes_image": ImageTk.PhotoImage(Image.open("src/Images/agnus.png").resize((125, 125))),
    "edith_image": ImageTk.PhotoImage(Image.open("src/Images/edith.png").resize((125, 125))),
    "margo_image": ImageTk.PhotoImage(Image.open("src/Images/margo.png").resize((125, 125))),
    "bank_heist_image": ImageTk.PhotoImage(Image.open("src/images/bankheist.jpg").resize((225, 125))),
    "moon_heist_image": ImageTk.PhotoImage(Image.open("src/images/moonheist.jpg").resize((225, 125)))
}

    # Sounds
        pygame.mixer.init()
        self.banana_sound = "src/sounds/banana.mp3"
        self.bob_sound = "src/sounds/kingBob.mp3"
        self.moon_sound = "src/sounds/moon.mp3"


    # Background
        bg_label = Label(window, bg=bg).place(x=0, y=0, relwidth=1, relheight=1)    

    # Top Row
        self.main_button_frame = Frame(window, width=500, height=275)
        self.main_button_frame.pack()
        self.otto_button = Button(self.main_button_frame, image = self.images["allow_image"], width = 500, height = 200, command=self.add_click,bd=0, bg=bg, activebackground=bg)
        self.otto_button.pack()

        self.per_second_frame = Frame(window, bg=bg)
        self.mps_label = Label(self.per_second_frame, text="Minions Per Second: " + str(self.mps),bd=0, bg=bg, font=bold_font)
        self.mps_label.pack(side=LEFT)
        self.mpc_label = Label(self.per_second_frame, text="Minions Per Click: " + str(self.mpc), bd=0, bg=bg, font=bold_font)
        self.mpc_label.pack(side=RIGHT)
        self.per_second_frame.pack(fill=X)
        self.click_label = Label(window, text="Total Minions: " + str(self.clicks), bg=bg, font=bold_font)
        self.click_label.pack()

        self.times1_bt = Button(self.per_second_frame, text="1", command=self.times1, bd=0, bg=bg, activebackground=bg)
        self.times1_bt.place(x=240)

        self.times10_bt = Button(self.per_second_frame, text="10", command=self.times10, bd=0, bg=bg, activebackground=bg)
        self.times10_bt.place(x=264)

        self.times20_bt = Button(self.per_second_frame, text="20", command=self.times20, bd=0, bg=bg, activebackground=bg)
        self.times20_bt.place(x=288)

    # Upgrades Row 1
        self.purchase_label = Label(window, text="Purchase Upgrades!", bg=bg).pack()
        self.upgrade_row1_frame = Frame(window, width = 500, height = 125, bg=bg)
        self.upgrade_row1_frame.pack()
        
        self.bob_button = Button(self.upgrade_row1_frame,image=self.images["bob1_image"],bd=0, bg=bg, activebackground=bg, 
            command=lambda: self.upgrade_button_clicked(self.bob_button_value, 1, "bob_button_value"))
        self.bob_button.place(x=0,y=0)
        self.bob_button_value = 1
        self.bob_lbl = Label(self.upgrade_row1_frame, text=self.bob_button_value, bd=0,bg=bg,activebackground=bg)
        self.bob_lbl.place(x=65,y=100)
        
        self.sad_minion_button = Button(self.upgrade_row1_frame,image=self.images["sad_image"],bd=0, bg=bg, activebackground=bg,
            command=lambda: self.upgrade_button_clicked(self.sad_minion_button_value, 2, "sad_minion_button_value")).place(x=130,y=0)
        self.sad_minion_button_value = 2
        self.sad_lbl = Label(self.upgrade_row1_frame, text=self.sad_minion_button_value, bd=0,bg=bg,activebackground=bg)
        self.sad_lbl.place(x=195,y=100)
        
        self.kevin_button = Button(self.upgrade_row1_frame,image=self.images["kevin_image"],bd=0, bg=bg, activebackground=bg, 
            command=lambda: self.upgrade_button_clicked(self.kevin_button_value, 5, "kevin_button_value")).place(x=260,y=0)
        self.kevin_button_value = 5
        self.kevin_lbl = Label(self.upgrade_row1_frame, text=self.kevin_button_value, bd=0,bg=bg,activebackground=bg)
        self.kevin_lbl.place(x=325,y=100)
        
        self.stuart_button = Button(self.upgrade_row1_frame,image=self.images["stuart_image"],bd=0, bg=bg, activebackground=bg, 
            command=lambda: self.upgrade_button_clicked(self.stuart_button_value, 10, "stuart_button_value")).place(x=390,y=0)
        self.stuart_button_value = 10
        self.stuart_lbl = Label(self.upgrade_row1_frame, text=self.stuart_button_value, bd=0,bg=bg,activebackground=bg)
        self.stuart_lbl.place(x=455,y=100)
        
    # Upgrades Row 2        
        self.upgrade_row2_frame = Frame(window, width=500, height=135, bg=bg)
        self.upgrade_row2_frame.pack()

        self.btGru_value = 20
        self.btGru = Button(self.upgrade_row2_frame, image= self.images["gru1_image"],bd=0, bg=bg, activebackground=bg, 
            command=lambda: self.row2_button_clicked(self.btGru_value, 1, "btGru_value"))
        self.btGru.place(x=0,y=-5)
        self.btGru_lbl = Label(self.upgrade_row2_frame, text=self.btGru_value, bd=0,bg=bg,activebackground=bg)
        self.btGru_lbl.place(x=60,y=120)

        self.btAgnes_value = 50
        self.btAgnes = Button(self.upgrade_row2_frame, image= self.images["agnes_image"],bd=0, bg=bg, activebackground=bg,
            command=lambda: self.row2_button_clicked(self.btAgnes_value, 2, "btAgnes_value")).place(x=135,y=-5)
        self.btAgnes_lbl = Label(self.upgrade_row2_frame, text=self.btAgnes_value, bd=0,bg=bg,activebackground=bg)
        self.btAgnes_lbl.place(x=180,y=120)

        self.btEdith_value = 100
        self.btEdith = Button(self.upgrade_row2_frame, image= self.images["edith_image"],bd=0, bg=bg, activebackground=bg,
            command=lambda: self.row2_button_clicked(self.btEdith_value, 5, "btEdith_value")).place(x=250,y=-5)
        self.btEdith_lbl = Label(self.upgrade_row2_frame, text=self.btEdith_value, bd=0,bg=bg,activebackground=bg)
        self.btEdith_lbl.place(x=305,y=120)

        self.btMargo_value = 200
        self.btMargo = Button(self.upgrade_row2_frame, image= self.images["margo_image"],bd=0, bg=bg, activebackground=bg, 
            command=lambda: self.row2_button_clicked(self.btMargo_value, 10, "btMargo_value")).place(x=375,y=-5)
        self.btMargo_lbl = Label(self.upgrade_row2_frame, text=self.btMargo_value, bd=0,bg=bg,activebackground=bg)
        self.btMargo_lbl.place(x=435,y=120)


    # Heist Row
        self.heist_frame = Frame(window, width='550', height='200', bg=bg)
        self.heist_label = Label(window, text="Do a Heist!", bg=bg).pack()

        bank_heist_button = Button(self.heist_frame, image= self.images["bank_heist_image"],
            command = self.start_bank_heist,bd=0, bg=bg, activebackground=bg)
        bank_heist_button.place(x=37.5,y=10)
        self.bank_heist_value = 5000
        self.bank_lbl = Label(self.heist_frame, text=self.bank_heist_value, bd=0, bg=bg, activebackground=bg)
        self.bank_lbl.place(x=135,y=150)
        
        moon_heist_button = Button(self.heist_frame, image= self.images["moon_heist_image"],
            command = self.start_moon_heist,bd=0, bg=bg, activebackground=bg)
        moon_heist_button.place(x=285.5,y=10)
        self.moon_heist_value = 10000
        self.moon_lbl = Label(self.heist_frame, text=self.moon_heist_value, bd=0, bg=bg, activebackground=bg)
        self.moon_lbl.place(x=382,y=150)


        self.heist_frame.pack(fill=X, side='bottom')   

        self.update_mps()
        window.mainloop()

    
MinionClicker()