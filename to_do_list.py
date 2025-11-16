import json
from tkinter import *
from tkinter import messagebox

FILE = "to_do_list.json"

#root = (Tk)
#window = Frame(root)

class ToDoList:
    def __init__(self, root):
        self.root = root
        root.title("To-Do List")
        root.geometry("620x500")

        # Data
        self.task = self.load_tasks()

        # Widgets
        self.entry = Entry(root, font=("Arial", 15)) #fg="#f7f6f2")
        self.entry.pack()
        self.entry.bind("<Return>", self.add_task_event) #tap enter to add a task after entering it in the given enter space

        # Buttons
        button_frame = Frame(root)
        button_frame.pack()
        
        Button(button_frame, text="Add Task", command=self.add_task) # Add button
        Button.pack(side="left")
        Button(button_frame, text="Delete", command=self.delete_selected) # delete button
        Button.pack(side="left", padx=6)
        Button(button_frame, text="Mark Done/Undone", command=self.toggle_done) # mark button
        Button.pack(side="left")
        Button(button_frame, text = "Prioritize", command=self.prioritize_task) # prioritize button
        Button.pack(side="left")
        #Button() #

        self.list_box = Listbox(root, font=("Arial",15), fg="#fcfcfc")
        self.list_box.pack(fill="both", expand = True, )

        self.refresh_list_box()
        
        
if __name__ == "__main__":
    root = Tk()
    app = ToDoList(root)
    root.mainloop()       

