from tkinter import *
import random
import webbrowser # Literally only for the helpline button.

legaljargon = "*By accessing, launching, interacting with, hovering near, thinking about, or otherwise acknowledging the existence of this software product (hereinafter referred to as ‘Gambler5000™’), the user hereby irrevocably acknowledges, accepts, and enthusiastically agrees that all outcomes, including but not limited to emotional distress, existential crises, compulsive spinning behaviour, broken monitors, failing papers at university (including but not limited to COMP121), and/or the utterance of the phrase ‘just one more spin’ shall be considered entirely the responsibility of the user. Under no circumstances shall the developer associated with Gambler5000™ be held liable for any losses, addictions, bad luck, financial ruin, or delusional belief that the machine is ‘due for a win.’ By continuing, the user further acknowledges that Gambler5000™ operates on highly sophisticated computational bullshit that is not understood by anyone and that any resemblance to fair decision-making is purely coincidental. Seriously dude, get some help. 18+ Only. Gamble Responsibly."
# I'm not trying to get sued, okay?

class Gambler5000:
    def __init__(self, parent):
        #Variables & default values, you start with 1000 Dollarydoos.
        self.parent = parent
        self.money = 200.0 #In this demo, the amount of money is completely functional. I did consider trying some sort of payment portal (using an API of some sorts?) for fun, but it's not worth the time as it's very complicated.
        self.status = "Enter an amount to gamble!" 
        self.no1 = 0
        self.no2 = 0
        self.no3 = 0
        
        self.canvas = Canvas(parent, width = 600, height = 600)
        self.title = self.canvas.create_text(300, 50, text = "Gambler5000™*", font = ("Playbill", "50"), fill = "red")
        self.subtitle = self.canvas.create_text(300, 95, text = "2 Matches = Double! | 3 Matches = Tenfold! | All Odd/All Even = No Loss!", font = ("Playbill", "18"), fill = "black")      
        self.text = self.canvas.create_text(300, 125, text = f"{self.status}", font = ("Playbill", "30"), fill = "black")
        
        self.background1 = self.canvas.create_rectangle(170, 200, 230, 400, fill = "black", outline = "red", width = 5)
        self.background2 = self.canvas.create_rectangle(270, 200, 330, 400, fill = "black", outline = "red", width = 5)
        self.background3 = self.canvas.create_rectangle(370, 200, 430, 400, fill = "black", outline = "red", width = 5)
        
        self.slot1 = self.canvas.create_text(200, 300, text = f"{self.no1}", font = ("Playbill", "100"), fill = "white") # Left Slot
        self.slot2 = self.canvas.create_text(300, 300, text = f"{self.no2}", font = ("Playbill", "100"), fill = "white") # Middle Slot
        self.slot3 = self.canvas.create_text(400, 300, text = f"{self.no3}", font = ("Playbill", "100"), fill = "white") # Right Slot
        
        self.rollbtn = Button(parent, text = "Roll!", font = ("Playbill", "50"), fg = "red", command = self.roll)
        self.rollbtn.place(x=250, y=425)
        self.amount = Entry(parent, justify = "center", font = (18))
        self.amount.place(x=218, y=550)
        
        self.balance = self.canvas.create_text(300, 170, text = f"Bal: ${self.money:.2f}", font = ("Playbill", "40"))
        
        self.canvas.grid(row = 0, column = 3)
        
        self.helpbtn = Button(parent, text = "Gambling Helpline", font = ("Ariel", "12"), command = self.gettinghelp) # You never know...
        self.helpbtn.place(x= 80, y=575)
        
        self.legaljargon = Label(parent, text = legaljargon, font = ("Ariel", "8"), justify = "center", wraplength = 550)
        self.legaljargon.grid(row = 1, column = 3, pady = 10, padx = 10)
        
        self.quitbtn = Button(parent, text = "Quit? Seriously?", font = ("Ariel", "12"), fg = "red", command = parent.destroy)
        self.quitbtn.place(x=400, y=575)
        
        
    def gettinghelp(self):
        webbrowser.open("https://gamblinghelpline.co.nz/")
    
    
    def roll(self):
        # The most annoying thing here was having to update those canvas items every single time.
        # Prevented most glitchy values (i.e. can't be broke, amountbet can't be empty, etc)
        self.rollbtn.config(state = "disabled") # Preventing multiple presses at once.
        self.amountbet = self.amount.get()
        
        if self.money <= 0:
            self.status = "You're broke, go home."
            self.update()
            return
        
        try:
            if float(self.amountbet) < 0.01:
                self.status = "Number cannot be less than or equal to 0."
                self.rollbtn.config(state = "active")
                self.update()
                return
            
            if float(self.amountbet) > self.money:
                self.status = "You cannot afford that!"
                self.rollbtn.config(state = "active")
                self.update()
                return
            
        except ValueError:
            if self.amountbet == "":
                self.status = "Still need to enter a number..."
                self.rollbtn.config(state = "active")
                self.update()
                return
            
            else:
                self.status = "Enter a valid number."
                self.rollbtn.config(state = "active")
                self.update()
                return

        self.amountbet = round(float(self.amount.get()), 2)
        if self.amountbet == 67:
            self.status = "Rolling... ⁶🤷‍⁷" #67 easter egg
        else:
            self.status = "Rolling..."
            
        self.money -= self.amountbet
        self.update()
        
        self.rolls = random.randint(6, 10)
        self.counter = 0
        self.rollanimation()       
              
              
    def rollanimation(self):
        self.no1 = random.randint(0, 9) # Numbers go from 0 to 9
        self.no2 = random.randint(0, 9)
        self.no3 = random.randint(0, 9)
        
        self.canvas.itemconfig(self.slot1, text = f"{self.no1}")
        self.canvas.itemconfig(self.slot2, text = f"{self.no2}")
        self.canvas.itemconfig(self.slot3, text = f"{self.no3}")
        
        self.counter += 1
        
        # Making it easier for player to spot odds and evens
        if self.no1 % 2 == 0:
            self.canvas.itemconfig(self.background1, outline = "red")     
        else:
            self.canvas.itemconfig(self.background1, outline = "yellow")     
        
        if self.no2 % 2 == 0:
            self.canvas.itemconfig(self.background2, outline = "red")     
        else:
            self.canvas.itemconfig(self.background2, outline = "yellow")    
        
        if self.no3 % 2 == 0:
            self.canvas.itemconfig(self.background3, outline = "red")     
        else:
            self.canvas.itemconfig(self.background3, outline = "yellow")     
        
        if self.counter < self.rolls:
            self.parent.after(100, self.rollanimation) # I was wondering how I will get the animation done, and I needed a way to pause the program so that the user can actually see the changes.
            
        else:
            if self.no1 == self.no2 == self.no3:
                self.status = f"Jackpot! You won ${self.amountbet*10:.2f}!"
                self.money += self.amountbet*10
                
            elif self.no1 == self.no2 or self.no1 == self.no3 or self.no2 == self.no3:
                self.status = "2 Numbers match! Double!"
                self.money += self.amountbet*2
             
            elif self.no1 % 2 == 0 and self.no2 % 2 == 0 and self.no3 % 2 == 0:
                self.status = "All even, no loss!"
                self.money += self.amountbet
             
            elif self.no1 % 2 == 1 and self.no2 % 2 == 1 and self.no3 % 2 == 1:
                self.status = "All odd, no loss!"
                self.money += self.amountbet 
             
            else:
                self.status = "Sorry, house wins!"
                
            
            self.update()
            self.rollbtn.config(state = "active")


    def update(self):
        self.canvas.itemconfig(self.text, text = f"{self.status}")
        self.canvas.itemconfig(self.balance, text = f"Bal: ${self.money:.2f}")



root = Tk()
root.title("Gambler5000")
instance = Gambler5000(root)
root.mainloop()