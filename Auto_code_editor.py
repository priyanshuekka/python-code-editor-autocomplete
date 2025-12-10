import jedi
import tkinter as tk

def auto_complete(code, line, column):
    script = jedi.Script(code)
    return [c.name for c in script.complete(line, column)]

def show_suggestions(suggestions):
    suggestions_text.delete("1.0", tk.END)
    suggestions_text.insert(tk.END, "\n".join(suggestions))

def ont_text_change(event):
    code = text.get("1.0", tk.END)
    line, column = text.index(tk.INSERT).split(".")
    suggestions = auto_complete(code, int(line), int(column))
    show_suggestions(suggestions)


# Window setup
window = tk.Tk()
window.title("Code Editor")

text = tk.Text(window, height=20, width=80)
text.pack()
text.bind("<Key>", ont_text_change)

suggestions_text = tk.Text(window, height=10, width=80)
suggestions_text.pack()

window.mainloop()
