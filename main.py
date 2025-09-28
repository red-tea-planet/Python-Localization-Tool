import tkinter as tk

from localization import Localization

# Initialize the localization tool
localization = Localization("localization.csv")

# Update the UI based on the given language
def update_text(language = "en"):
    localization.set_language(language)

    label["text"] = localization.get_text("label_text")
    button["text"] = localization.get_text("button_text")

    menubar.entryconfig(1, label=localization.get_text("menu_file"))
    file_menu.entryconfig(0, label=localization.get_text("menu_file_exit"))

    menubar.entryconfig(2, label=localization.get_text("menu_language"))
    language_menu.entryconfig(0, label=localization.get_text("menu_language_english"))
    language_menu.entryconfig(1, label=localization.get_text("menu_language_spanish"))
    language_menu.entryconfig(2, label=localization.get_text("menu_language_french"))
    language_menu.entryconfig(3, label=localization.get_text("menu_language_german"))
    language_menu.entryconfig(4, label=localization.get_text("menu_language_italian"))



# Initialize tkinter window
root = tk.Tk()
root.geometry("300x300")
root.title("Localization showcase")

# Widgets that only exist to demonstrate translation feature
frame = tk.Frame(root, width=300, height=300)
frame.pack(expand=tk.TRUE, fill=tk.BOTH)

label = tk.Label(frame)
label.pack(expand=tk.TRUE)

button = tk.Button(frame)
button.pack(expand=tk.TRUE)

menubar = tk.Menu(root)
root.config(menu=menubar)

# File button that only contains an exit button
file_menu = tk.Menu(menubar,tearoff=0)

file_menu.add_command(label="", command=root.destroy) # Exit
menubar.add_cascade(label="", menu=file_menu)

# Language button that shows a list of languages to pick from
language_menu = tk.Menu(menubar, tearoff=0)
language_menu.add_command(label="", command=lambda: update_text("en")) # English
language_menu.add_command(label="", command=lambda: update_text("es")) # Spanish
language_menu.add_command(label="", command=lambda: update_text("fr")) # French
language_menu.add_command(label="", command=lambda: update_text("de")) # German
language_menu.add_command(label="", command=lambda: update_text("it")) # Italian
menubar.add_cascade(label="", menu=language_menu)

# Update UI once application is started
update_text()

# Run application
root.mainloop()