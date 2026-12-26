"""def describe(func):
    def wrapper(*arg, **kwarg):
        func(*arg, **kwarg)
        print(f"tall")
    return wrapper

@describe
def know_gender(gender):
    if gender == "Boy":
        print(f"He is a {gender}")
    else:
        print(f"She is a {gender}")
know_gender(gender = "Boy")"""

"""try:
    num = int(input("enter a number: "))
    div = 1/num
    print(div)
except ZeroDivisionError:
    print("it cannot divide by 0 IDIOT!")
except ValueError:
    print("invalid input")
except Exception:
    print("wrong input")
finally:
    print("clean up")"""
"""import os
file_path = "C:/Users/Admin/Desktop"

if os.path.exists(file_path):
    print(f"The location'{file_path}' exists")
    if os.path.isfile(file_path):
        print(f"This is a file")
    elif os.path.isdir(file_path):
        print("This is a directory")
else:
    print("The location doesn't exist")"""


import json
import csv
import json
'''datas = [['lizard', 'snake', 'frog'],
         ['chicken', 'turkey', 'duck'],
         ['lioness', 'tiger', 'wolf']]'''
"""datas = {
        "ola": "python",
         "lekan": "html",
         "xyion" :"java script"
         }
file_path = "C:/Users/Admin/Desktop/output.json"

try:
    with open(file_path, "w", newline = "") as file:
       # writer = csv.writer(file)
        #for row in datas:
         #   writer.writerow(row)
        json.dump(datas, file,  indent=4)
        print(f"The csv file'{file_path}' was created")
except FileExistsError:
    print(f"'{file_path}' already exist")


data = "i love coding"
file_path = "C:/Users/Admin/Desktop/output.txt"

with open(file_path, "w") as file:
    file.write(data)
    print(f"the file text '{file_path}' was created")"""

"""import csv
file_path = "C:/Users/Admin/Desktop/output.csv"

with open(file_path, "r",) as file:
    content = csv.reader(file)
    for line in content:
        print(line)
   # print(content)"""

import datetime
import time
import pygame
def set_alarm(set_time):
    while True:
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        sound = "alarm_song.mp3"
        print(current_time)
        if set_time == current_time:
            print("Time up 😴")
            pygame.mixer.init()
            pygame.mixer.music.load(sound)
            pygame.mixer.music.play()

            while pygame.mixer.music.get_busy():
                time.sleep(1)
            break
        time.sleep(1)


if __name__ == "__main__":
    set_time = input("set alarm(Hrs:Mins:Secs): ")
    set_alarm(set_time)
