from tkinter import *
from tkinter import messagebox
from random import choice,randint,shuffle
import pyperclip
window=Tk()
window.title("Password manager")
window.config(padx=50,pady=50,)
# ---------------------------- PASSWORD GENERATOR ------------------------------- #
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

def generate_password():
    password_letters =[choice(letters) for _ in range(randint(8, 10))]
    password_symbols=[choice(symbols) for _ in range(randint(2, 4))]
    password_numbers =[choice(numbers) for _ in range(randint(2, 4))]

    password_list=password_numbers+password_symbols+password_letters
    shuffle(password_list)

    password = "".join(password_list)

    password_entry.insert(0,password)
    pyperclip.copy(password)
# ---------------------------- SAVE PASSWORD ------------------------------- #
def save():
    website=website_entry.get()
    email_username=email_username_entry.get()
    password=password_entry.get()
    if len(website)==0 or len(email_username)==0 or len(password)==0:
        messagebox.showerror("Error",'Please fill all the fields')
    else:
        messagebox.askokcancel(title="Website",
                               message=f"These are the details entered: {website}\nEmail:{email_username}\n Password:{password}\nIs it okay to save?")

        with open("data.txt", "a") as data_file:
            data_file.write(f"{website},{email_username},{password}\n")
            website_entry.delete(0, END)
            password_entry.delete(0, END)


# ---------------------------- UI SETUP ------------------------------- #
canvas=Canvas(window,width=200,height=200,)
logo_img=PhotoImage(file="logo.png")
canvas.create_image(100,100,image=logo_img)
canvas.grid(row=0,column=0)
# label
website_label=Label(window,text="Website:")
website_label.grid(row=1,column=0)
email_username_label=Label(window,text="Email/Username:")
email_username_label.grid(row=2,column=0)
password_label=Label(window,text="Password:")
password_label.grid(row=3,column=0)
# entry
website_entry=Entry(width=35)
website_entry.grid(row=1,column=1,columnspan=2)
website_entry.focus()

email_username_entry=Entry(width=36)
email_username_entry.grid(row=2,column=1,columnspan=2)
email_username_entry.insert(0,"singhgarvit198@gmail.com")
password_entry=Entry(width=21)
password_entry.grid(row=3,column=1)
# button
generate_password_button=Button(window,text="Generate password",command=generate_password)
generate_password_button.grid(row=3,column=2)
add_button=Button(window,text="Add",width=36,command=save)
add_button.grid(row=4,column=1,columnspan=2)



window.mainloop()