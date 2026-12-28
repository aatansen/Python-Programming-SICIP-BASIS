# 2.4 Basic GUI with tkinter
import tkinter as tk

window = tk.Tk()
window.title("Basic GUI")
window.geometry("250x100")

label = tk.Label(window, text="Hello, Tkinter!")
label.pack(pady=10)

button = tk.Button(window, text="Close", command=window.destroy)
button.pack()

# Close automatically so the example can run without user input.
window.after(1000, window.destroy)
window.mainloop()
