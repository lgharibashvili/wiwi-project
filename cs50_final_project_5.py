from tkinter import *
from tkinter import messagebox
import pyttsx3 as tts
import random
import sys

class App(Tk):

    def __init__(self, points, rounds):
        super().__init__()

        self.title("Math Challenge!!!")
        self.geometry("400x450")

        self.header = Label (self, text = "This is Mental Math!", font = ("Times", 18))
        self.header.pack(pady = 20)

        self._operation = 'default'
        self._difficulty = 'default'
        self._answer = 'default'
        self._user_input = 'default'
        self._prompt = 'default'
        self._got_correct_answer = False
        self._score = points
        self._round = rounds
        self._operation_pressed = False
        self._difficulty_pressed = False

        self.round_label = Label(self, text = f"Round {self._round}", font = ("Times", 16))
        self.round_label.place(x = 160, y=65)
        self.header.pack(pady = 30)

        Buttons(self)
    
    def __str__(self):
        return "won" if self._got_correct_answer else "lost"

    def get_operation(self, operation: str) -> None:
        """set either +, -, or * based on user choice"""
        if self._operation_pressed == False:
            self._operation = operation
            self._operation_pressed = True
            print(self._operation)
        else:
            messagebox.showwarning("warning", "Already selected")


    def get_difficulty(self, difficulty: int) -> None:
        """set a difficulty from user input"""
        if self._difficulty_pressed == False:
            self._difficulty = difficulty
            self._difficulty_pressed = True
            print (self._difficulty)
        else:
            messagebox.showwarning("warning", "Already selected")

    def problem(self) -> str:
        """takes in the operation and its difficulty and returns a problem"""
        operation = self._operation
        difficulty = self._difficulty
        print(operation)
        print (difficulty)
        if operation == 'default' or difficulty =='default':
            messagebox.showwarning("warning", "Make sure to select operation and difficulty")
        else:
            if difficulty == 1:
                x, y = random.sample(range (0, 9), 2)
            elif difficulty == 2:
                x, y = random.sample(range (10, 99), 2)
            else:
                x, y = random.sample(range (100, 1000), 2)
            
            if operation == "+":
                self._answer = x+ y
            elif operation == "-":
                operation = "minus"
                self._answer = x - y
            else:
                operation = "multiplied by"
                self._answer = x * y

            print (f"{x} {operation} {y}?")

            return f"{x} {operation} {y}?"
    
    def launch_window(self):
        self._prompt = self.problem()
        if self._prompt != None:
            self.input_window = InputWindow(self.update, self._prompt)

    def update(self, input):
        self._user_input = input
        self.user_input_validity(self._user_input)

    def user_input_validity(self: str, input):
        """
        checks the user input if it is good then adds one to the score
        else it gives a user another chance

        """
        print (self._user_input)
        print(self._answer)
        if int(self._user_input) == self._answer:
            self._got_correct_answer = True
            print(self._got_correct_answer)
            self._score += 1
            messagebox.showinfo("status", f"Correct, points = {self._score}")
            self.destroy()
        else:
            messagebox.showerror("status",f"Wrong answer! points = {self._score}")
            self.destroy()

    def exit(self):
        response = messagebox.askyesno("", "Are you sure you want to exit?")
        if response:
            sys.exit()


class Buttons(Frame):
    def __init__(self, parent):
        super().__init__(parent)

        self.pack()

        #set up buttons for operation selection
        self.operation_label = Label(self, text = "Choose an operation:", font = ("Times", 16))

        self.button_plus = Button (self, text = "+", font = ("Times", 16), activebackground="grey", command = lambda: parent.get_operation("+"))
        self.button_minus = Button (self, text = "-", font = ("Times", 16), activebackground="grey",command = lambda: parent.get_operation("-"))
        self.button_multiply = Button (self, text = "*", font = ("Times", 16),activebackground="grey", command = lambda: parent.get_operation("*"))


        #set up buttons for difficuly selection
        self.select_difficulty = Label(self, text = "Choose the difficulty:", font = ("Times", 16))

        self.button_1 = Button (self, text = "1", font = ("Times", 16), activebackground="grey",command = lambda: parent.get_difficulty(1))
        self.button_2 = Button (self, text = "2", font = ("Times", 16), activebackground="grey",command = lambda: parent.get_difficulty(2))
        self.button_3 = Button (self, text = "3", font = ("Times", 16), activebackground="grey",command = lambda: parent.get_difficulty(3))

        #set up second_window launch button
        self.entry_launch = Button (self, text = "Launch entry space", font = ("Times", 16), command = parent.launch_window) 

        self.button_exit = Button (self, text = "Exit the program", font = ("Times", 14), background="light grey", activebackground="white", command = parent.exit)
        #show the buttons
        self.operation_label.grid(row = 0, column = 0, columnspan = 3)
        self.button_plus.grid(row = 1, column=0, ipadx=10, ipady=5, padx = (0,5), pady = 10)
        self.button_minus.grid(row = 1, column=1, ipadx=10, ipady=5, pady = 10)
        self.button_multiply.grid(row = 1, column=2, ipadx=10, ipady=5, padx = (5,0),pady = 10)

        self.select_difficulty.grid(row = 8, column =0, columnspan=3 )
        self.button_1.grid(row = 9, column=0, ipadx=10, ipady=5, padx = (0,5), pady = 10)
        self.button_2.grid(row = 9, column=1, ipadx=10, ipady=5, pady = 10)
        self.button_3.grid(row = 9, column=2, ipadx=10, ipady=5, padx = (5,0), pady = 10)

        self.entry_launch.grid(row=20, column = 0, columnspan = 3)

        self.button_exit.grid (row = 30, column = 0, columnspan=3, padx = 5, pady=10)

class InputWindow:
    def __init__(self, update, prompt):
        self.top = Toplevel()
        self.frame = Frame(self.top)
        self.update = update

        self.equation = prompt

        print (self.equation)

        label = Label (self.top, text = "Input the value:", font = ("Times", 12))
        label.grid(row=2, column=0, padx=10, pady=10)

        self.input = StringVar()
        entry = Entry(self.top, width = 10, textvariable=self.input)
        entry.grid(row=3, column=0, padx = 10, pady =10)

        #set up a text to speech button
        self.button_speech = Button (self.top, text = "Listen to the problem", font = ("Times", 12), command = self.text_to_speech)
        self.button_speech.grid(row=1, column = 0, padx =10, pady=10)
        
        submit_button = Button (self.top, text = "submit", font = ("Times", 12), command = self.submit)
        submit_button.grid(row=4, column=0, padx = 10, pady =10)

        self.frame.grid (padx = 20, pady = 10)

    def text_to_speech(self):
        self.button_speech.config(text ="Listen again")
        engine = tts.init()
        voices = engine.getProperty("voices")
        engine.setProperty("voice", voices[1].id)
        engine.say(self.equation)
        engine.runAndWait()
    
    def submit(self):
        answer = self.input.get()
        try:
            int(answer)
        except ValueError:
            messagebox.showerror("incorrect input",f"Input an integer!")
            answer = self.input.get()
        else:
            self.update(answer)
            self.top.withdraw()
    

def main():
    rounds = 1
    points = 0
    while rounds <11:
        app = App(points, rounds)
        app.mainloop()
        print (app.__str__())
        if app.__str__() == "won":
            points +=1
        rounds +=1
        print (rounds, points)


if __name__ == "__main__":
    main()
