from tkinter import *

root = Tk()
root.title('Getting Started with Tkinter')
root.geometry("500x500")
root.configure(bg="white")

# Row 0: Principal, Interest Rate, Time
Label(root, text="Principal", fg="black", bg="lightblue").grid(row=0, column=0, pady=5, padx=10)
e = Entry(root)
e.grid(row=1, column=0)

Label(root, text="Interest Rate", fg="black", bg="lightblue").grid(row=0, column=1, pady=5, padx=10)
en = Entry(root)
en.grid(row=1, column=1)

Label(root, text="Time", fg="black", bg="lightblue").grid(row=0, column=2, pady=5, padx=10)
entry = Entry(root)
entry.grid(row=1, column=2)

# Result label
Label(root, text="Amount", fg="black", bg="lightblue").grid(row=15, column=1, pady=10, padx=10)
l = Label(root, text="              ", fg="white", bg="grey")
l.grid(row=16, column=1, pady=5, padx=10)

# Function must be above button
def cal():
    principal = float(e.get())
    rate = float(en.get())
    time = float(entry.get())
    interest = (principal * rate * time) / 100
    amount = principal + interest
    l.config(text=f"Interest: {interest:.2f}, Amount: {amount:.2f}")



Button(root, text="Calculate", command=cal).grid(row=18, column=1, pady=20)

root.mainloop()
