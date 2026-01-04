from tkinter import * 

window = Tk()
window.title("password strength measuring")
window.geometry("300x400")

def pass_strength(password):
    password= pass_entry.get()
    length = len(password)

    if length< 6:
        return "Weak"
    elif length==8:
        return "Medium"
    elif length>8:
        return "Strong"
    
def pass_check():
    password= pass_entry.get()
    strength= pass_strength(password)
    result_lable.config(text="Strength: " + strength)

Label(window, text="enter password").pack()
pass_entry=Entry(window)
pass_entry.pack()

Button(window, text="test strength", command=pass_check).pack()

result_lable = Label(window, text="")
result_lable.pack()

window.mainloop()