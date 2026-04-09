from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

root=Tk()
root.title("Denomination calculator")
root.configure(bg="yellow")
root.geometry("700x500")

upload=Image.open("denomination.png")
upload=upload.resize((300,300))
image=ImageTk.PhotoImage(upload)
label=Label(root, image=image, bg="yellow")
label.place(x=180, y=10)

label1=Label(root, text="welcome! This is the Denomination Counter Application.", bg="yellow")
label1.place(relx=0.5, y=340, anchor=CENTER)

def topwin():
    #top window
    Top=Toplevel(root)
    Top.title("Currency Denomination Calculator")
    Top.configure(bg="pink")
    Top.geometry("600x400")
    lbl=Label(Top, text="Enter the amount to calculate:", bg="pink", font=("Arial", 14))
    lbl.place(x=50, y=90)
    entry=Entry(Top)
    entry.place(x=200, y=80)
    l1=Label(Top, txt="2000:", bg="pink", font=("Arial", 14))
    l1.place(x=50, y=150)
    l2=Label(Top, text="500:", bg="pink", font=("Arial", 14))
    l2.place(x=50, y=200)
    l3=Label(Top, text="100:", bg="pink", font=("Arial, 14"))
    l3.place(x=50, y=250)

    t1=Entry(Top)
    t1.place(x=270, y=150)
    t2=Entry(Top)
    t2.place(x=270, y=200)
    t3=Entry(Top)
    t3.place(x=270, y=250)

    def calculate():
        try:
            amount=int(entry.get())

            note2000=amount // 2000
            amount=amount % 2000
            note500=amount // 500
            amount=amount % 500
            note100=amount // 100
            amount=amount % 100
            t1.delete(0, END)
            t2.delete(0,END)
            t3.delete(0,END)
            t1.insert(0,str(note2000))
            t2.insert(0,str(note500))
            t3.insert(0,str(note100))
        except ValueError:
            messagebox.showerror("Error", "please enter a valid amount.")
    btn=Button(Top, text="calculate", command=calculate, bg="brown", fg="white")
    btn.place(x=260, y=300)
