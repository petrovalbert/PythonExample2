#!/usr/bin/env python3
from tkinter import *
from tkinter import filedialog
from tkinter.messagebox import showinfo

from pathlib import Path

## File and Dir open function
def OpenDir():
    home = Path.home()
    dirpath = filedialog.askdirectory(initialdir=home)
    if dirpath != "":
        lab['text'] = dirpath
        selected_dir.set(dirpath)

def OpenDir1():
    home = Path.home()
    dirpath = filedialog.askdirectory(initialdir=home)
    if dirpath != "":
        lab1['text'] = dirpath
        selected_dir2.set(dirpath)


root = Tk()
root.title("Чтение файлов госпошлин")
root.geometry("500x170")
root.resizable(0, 0)

root.columnconfigure(index=1, weight=1)

# dir for gp; dir2 for saving table
selected_dir = StringVar(value="")
selected_dir2 = StringVar(value="")

#dir_select_button = Button(text="Обзор", command=OpenDir(lab, selected_dir))
dir_select_button = Button(text="Обзор", command=OpenDir)
dir_select_button.grid(row=0, column=0, padx=4, pady=4)

dir2_select_button = Button(text="Обзор", command=OpenDir1)
dir2_select_button.grid(row=1, column=0, padx=4, pady=4)

lab = Label(text="Выберите папку с госпошлинами", bg="white")
lab.grid(row=0, column=1, padx=[0, 4], pady=4, sticky=EW)

lab1 = Label(text="Выберите папку для сохранения готовой таблицы", bg="white")
lab1.grid(row=1, column=1, padx=[0, 4], pady=4, sticky=EW)

lab3 = Label(text="Название таблицы\nдля сохранения", justify="left")
lab3.grid(row=2, column=0, pady=4)

entry = Entry(bg="white")
entry.grid(row=2, column=1, padx=[0, 4], pady=4, sticky=EW)

### Launch button and function
def DirInfo():
    showinfo(title="Не выбрана папка с госпошлинами", message="Необходимо\
 выбрать папку с госпошлинами")
def Dir2Info():
    showinfo(title="Не выбрана папка для сохранения таблицы", message="Необходимо\
 выбрать папку для сохранения таблицы")

def FileNameInfo():
    showinfo(title="Не указано название для готового файла", message="Необходимо\
 указать название файла для сохранение результатов программы")

def TestVariable():
    return_flag = 1
    if selected_dir.get() == "":
        return_flag = 0
        DirInfo()
    elif selected_dir2.get() == "":
        return_flag = 0
        Dir2Info()
    elif entry.get() == "":
        return_flag = 0
        FileNameInfo()
    return return_flag

from parsepdf_class import LaunchParser

def LaunchProgramm():
    if TestVariable():
        full_file_path = selected_dir2.get() + "/" + entry.get() + ".xlsx"
        if LaunchParser(selected_dir.get(), full_file_path):
            showinfo(title="Обработка завершена", 
                     message="Обработка завершена")
        else:
            showinfo(title="Обработка не завершена", 
                     message="ОШИБКА. Обработка не завершена")

#
launch_button = Button(text="Запуск обработки", command=LaunchProgramm)
launch_button.grid(row=3, column=0, columnspan=2, pady=1)

root.mainloop()
