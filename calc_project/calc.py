import tkinter as tk

def press(text):
    label["text"] = label["text"] + text

def clear():
    label["text"] = ""

def calculate():
    text = label["text"]

    if "+" in text:
        a, b = text.split("+")
        res = int(a) + int(b)
    elif "-" in text:
        a, b = text.split("-")
        res = int(a) - int(b)
    elif "*" in text:
        a, b = text.split("*")
        res = int(a) * int(b)
    elif "/" in text:
        a, b = text.split("/")
        if int(b) == 0:
            label["text"] = "Ошибка"
            return
        res = int(a) / int(b)
    else:
        return

    label["text"] = str(res)

root = tk.Tk()
root.title("Калькулятор")

label = tk.Label(root, text="", font=("Arial", 20))
label.grid(row=0, column=0, columnspan=4)

btn_7 = tk.Button(root, text="7", width=5, height=2, command=lambda: press("7"))
btn_7.grid(row=1, column=0)

btn_8 = tk.Button(root, text="8", width=5, height=2, command=lambda: press("8"))
btn_8.grid(row=1, column=1)

btn_9 = tk.Button(root, text="9", width=5, height=2, command=lambda: press("9"))
btn_9.grid(row=1, column=2)

btn_div = tk.Button(root, text="/", width=5, height=2, command=lambda: press("/"))
btn_div.grid(row=1, column=3)

btn_4 = tk.Button(root, text="4", width=5, height=2, command=lambda: press("4"))
btn_4.grid(row=2, column=0)

btn_5 = tk.Button(root, text="5", width=5, height=2, command=lambda: press("5"))
btn_5.grid(row=2, column=1)

btn_6 = tk.Button(root, text="6", width=5, height=2, command=lambda: press("6"))
btn_6.grid(row=2, column=2)

btn_mul = tk.Button(root, text="*", width=5, height=2, command=lambda: press("*"))
btn_mul.grid(row=2, column=3)

btn_1 = tk.Button(root, text="1", width=5, height=2, command=lambda: press("1"))
btn_1.grid(row=3, column=0)

btn_2 = tk.Button(root, text="2", width=5, height=2, command=lambda: press("2"))
btn_2.grid(row=3, column=1)

btn_3 = tk.Button(root, text="3", width=5, height=2, command=lambda: press("3"))
btn_3.grid(row=3, column=2)

btn_sub = tk.Button(root, text="-", width=5, height=2, command=lambda: press("-"))
btn_sub.grid(row=3, column=3)

btn_0 = tk.Button(root, text="0", width=5, height=2, command=lambda: press("0"))
btn_0.grid(row=4, column=0)

btn_eq = tk.Button(root, text="=", width=5, height=2, command=calculate)
btn_eq.grid(row=4, column=1)

btn_add = tk.Button(root, text="+", width=5, height=2, command=lambda: press("+"))
btn_add.grid(row=4, column=2)

btn_clear = tk.Button(root, text="C", width=5, height=2, command=clear)
btn_clear.grid(row=4, column=3)

root.mainloop()
