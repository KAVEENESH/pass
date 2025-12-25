from tkinter import *
import random
a = Tk()
a.title('something')
a.geometry('300x300')
g = ['A','B','C','D','E','F','G','H','I','J',
     'K','L','M','N','O','P','Q','R','S','T',
     'U','V','W','X','Y','Z']
h = [1,2,3,4,5,6,7,8,9]
ba = random.sample(g + h, 9)
b = ''.join(map(str, ba))
print(b)
c = Entry(a, bg='yellow')
c.pack()
def e():
    if c.get() == b:
        Label(a, text='good', fg='green').pack()
    else:
        Label(a, text='hmm try again', fg='red').pack()
Button(a, text='check', command=e).pack()
a.mainloop()