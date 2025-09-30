from tkinter import *
from tkinter import ttk


root = Tk()
root.title("Gmail cleanup")

mainframe = ttk.Frame(root, padding=(3, 3, 12, 12))
mainframe.grid(column=0, row=0, sticky=(N, W, E, S))

#title
ttk.Label(mainframe, text="Empty email inbox").grid(column=1, row=1, sticky=W)


ttk.Label(mainframe, text="User email").grid(column=1, row=2, sticky=W)
userEmail = StringVar()
userEmail_input = ttk.Entry(mainframe, width=10, textvariable=userEmail)
userEmail_input.grid(column=2, row=2, sticky=(W, E))

ttk.Label(mainframe, text="User password").grid(column=1, row=3, sticky=W)
userPassword = StringVar()
userPassword_input = ttk.Entry(mainframe, width=10, textvariable=userPassword)
userPassword_input.grid(column=2, row=3, sticky=(W, E))

ttk.Label(mainframe, text="Delete emails from").grid(column=1, row=4, sticky=W)
userPassword = StringVar()
userPassword_input = ttk.Entry(mainframe, width=10, textvariable=userPassword)
userPassword_input.grid(column=2, row=4, sticky=(W, E))


root.mainloop()