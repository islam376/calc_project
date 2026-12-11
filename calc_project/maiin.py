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
