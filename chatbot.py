import tkinter as tk

def send():
    user = entry.get().lower()

    if user == "hi":
        response = "Hello!"
    elif user == "how are you":
        response = "I am fine."
    elif user == "bye":
        response = "Goodbye!"
    else:
        response = "I don't understand."

    chat.insert(tk.END, "You: " + user + "\n")
    chat.insert(tk.END, "Bot: " + response + "\n\n")
    entry.delete(0, tk.END)

root = tk.Tk()
root.title("Rule-Based Chatbot")

chat = tk.Text(root, height=15, width=50)
chat.pack()

entry = tk.Entry(root, width=40)
entry.pack()

button = tk.Button(root, text="Send", command=send)
button.pack()

root.mainloop()