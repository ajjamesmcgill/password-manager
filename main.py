from tkinter import *
from tkinter import messagebox
from random import choice, randint, shuffle
import pyperclip
import json


# ---------------------------- PASSWORD GENERATOR ------------------------------- #

def generate_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u',
               'v',
               'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q',
               'R',
               'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    password_letters = [choice(letters) for _ in range(randint(8, 10))]
    password_numbers = [choice(numbers) for _ in range(randint(2, 4))]
    password_symbols = [choice(symbols) for _ in range(randint(2, 4))]

    password_list = password_symbols + password_numbers + password_letters
    shuffle(password_list)

    password = ''.join(password_list)
    password_entry.insert(0, password)
    pyperclip.copy(password)


# ---------------------------- SAVE PASSWORD ------------------------------- #
def save_data():
    website = website_entry.get()
    username = em_user_entry.get()
    password = password_entry.get()
    new_data = {
        website: {
            'email': username,
            'password': password,
        }}

    if len(website) == 0 or len(username) == 0 or len(password) == 0:
        messagebox.showinfo(title='Warning', message='Please do not leave any fields empty')
    else:
        is_ok = messagebox.askokcancel(title=website, message=f'Details entered:\n Email/Username: {username}\n '
                                                              f'Password: {password}\n Click "Ok" to save and proceed')
        if is_ok:
            try:
                with open('data.json', mode='r') as data_file:
                    # Reading the old data
                    data = json.load(data_file)
            except FileNotFoundError:
                with open('data.json', 'w') as data_file:
                    json.dump(new_data, data_file, indent=4)
            else:
                # Updating the data with new data
                data.update(new_data)

                with open('data.json', 'w') as data_file:
                    # Saving that new data
                    json.dump(data, data_file, indent=4)

            finally:
                website_entry.delete(0, END)
                em_user_entry.delete(0, END)
                password_entry.delete(0, END)


def find_password():
    website = website_entry.get()
    if len(website) == 0:
        messagebox.showinfo(title='Error', message='Please enter the name of the website')
    else:
        try:
            with open('data.json', 'r') as data_file:
                data = json.load(data_file)
        except FileNotFoundError:
            messagebox.showinfo(title='Error', message="There are currently no saved usernames or passwords")
        else:
            if website in data:
                username = data[website]['email']
                password = data[website]['password']
                messagebox.showinfo(title=f'{website}', message=f'username:{username}, password:{password}')
            else:
                messagebox.showinfo(title='Error', message='There are no sites saved under this name')


# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title('Password Manager')
window.config(padx=50, pady=50)

canvas = Canvas(height=200, width=200)
logo_image = PhotoImage(file='logo.png')
canvas.create_image(100, 100, image=logo_image)
canvas.grid(row=0, column=1)

website_label = Label(text='Website:')
website_label.grid(row=1, column=0)
em_user_label = Label(text='Email/Username:')
em_user_label.grid(row=2, column=0)
password_label = Label(text='Password:')
password_label.grid(row=3, column=0)

website_entry = Entry(width=20)
website_entry.grid(row=1, column=1)
website_entry.focus()
em_user_entry = Entry(width=35)
em_user_entry.grid(row=2, column=1, columnspan=2)
em_user_entry.insert(0, 'example.email@gmail.com')
password_entry = Entry(width=20)
password_entry.grid(row=3, column=1)

genpass_button = Button(text='Generate Password', width=11, command=generate_password)
genpass_button.grid(column=2, row=3)

add_button = Button(text='Add', width=33, command=save_data)
add_button.grid(column=1, row=4, columnspan=2)

search_box = Button(text='Search', width=11, command=find_password)
search_box.grid(column=2, row=1)

window.mainloop()
