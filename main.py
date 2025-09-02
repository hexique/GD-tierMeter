# main.py
# GD TierMeter v0.5 beta — by HeXi and Zenith

import json
import tkinter as tk
from tkinter import ttk
from vars import *

def load(path = ""):
    print("loading data...")
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def sort(array):
    return sorted(array, key=lambda item: int(item["points"]), reverse=True)

def calculateScore(levels):
    result = 0
    i = 0
    for level in levels:
        if level["points"] != "?":
            if i < len(COEFFICIENTS):
                result += int(level["points"]) * COEFFICIENTS[i]
            print(result)
        i += 1
        if i > 5 or i >= len(levels):
            return round(result, 1)

def add(levelName):
    global inputLevels, output, result
    try:
        inputLevels.append(data[formatedData.index(levelName)])
    except ValueError:
        for level in data:
            if level["name"].lower().strip().startswith(levelName.lower().strip()):
                inputLevels.append(level)
                break
    inputLevels = sort(inputLevels)
    result = ''
    i = 0
    for level in inputLevels:
        i += 1
        result += f'\n{i}. {level["name"]} by {level["author"]} ({level["points"]})'
    result = f'Score: {calculateScore(inputLevels)}\n' + result
    output["text"] = result

def clear():
    global inputLevels
    inputLevels = []
    output["text"] = ''

data = load("data.json")
formatedData = [f'{level["name"]} by {level["author"]}' for level in data]

if __name__ == "__main__":
    root = tk.Tk()
    root.title(f'GD TierMeter {VERSION}')
    root.geometry('500x500')
    
    tk.Label(root, text="GD TierMeter", font=("Helvetica", 35)).pack()
    levelInput = ttk.Combobox(root, values=formatedData, width=37)
    levelInput.pack()
    output = tk.Label(root, justify='left')
    output.place(x=15, y=100)
    ttk.Button(root, text="+", width=2, command=lambda: add(levelInput.get())).place(x=200, y=80)
    ttk.Button(root, text="Clear", command=clear).place(x=222, y=80)



    root.mainloop()