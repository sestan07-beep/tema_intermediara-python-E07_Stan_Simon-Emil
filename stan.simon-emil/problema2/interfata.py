import tkinter as tk
import pandas as pd
import matplotlib.pyplot as plt

X = len("Simon-Emil")
Y = len("Stan")

df = pd.read_excel("data.xlsx")
plt.style.use("seaborn-v0_8-whitegrid")


def grafic_toate():
    plt.figure()
    plt.plot(df["Durata"], label="Durata")
    plt.plot(df["Puls"], label="Puls")
    plt.plot(df["MaxPuls"], label="MaxPuls")
    plt.plot(df["Calorii"], label="Calorii")
    plt.title("Toate valorile")
    plt.legend()
    plt.show()


def grafic_primele():
    primele = df.head(X)
    plt.figure()
    plt.plot(primele["Durata"], label="Durata")
    plt.plot(primele["Puls"], label="Puls")
    plt.plot(primele["Calorii"], label="Calorii")
    plt.title("Primele " + str(X) + " valori")
    plt.legend()
    plt.show()


def grafic_ultimele():
    ultimele = df.tail(Y)
    plt.figure()
    plt.plot(ultimele["Durata"], color="orange", marker=".", label="Durata")
    plt.plot(ultimele["Puls"], color="blue", marker=".", label="Puls")
    plt.title("Ultimele " + str(Y) + " valori")
    plt.legend()
    plt.show()


fereastra = tk.Tk()
fereastra.title("Grafice")
fereastra.geometry("950x750")
fereastra.config(bg="#7A8450")

tk.Label(fereastra, text="Graficele pentru problema 2", font=("Times New Roman", 38, "bold", "italic"),
         bg="#7A8450", fg="#3D4325").pack(pady=(40, 0))
tk.Label(fereastra, text="Stan Simon-Emil - 421E", font=("Times New Roman", 24),
         bg="#7A8450", fg="#F2E2BA").pack(pady=(0, 36))

stil = {"font": ("Times New Roman", 24), "width": 42, "pady": 30, "bg": "#3D4325", "fg": "#F2E2BA",
        "activebackground": "#949D6A", "activeforeground": "#3D4325"}

tk.Button(fereastra, text="Toate valorile", command=grafic_toate, **stil).pack(pady=16)
tk.Button(fereastra, text="Primele " + str(X) + " valori", command=grafic_primele, **stil).pack(pady=16)
tk.Button(fereastra, text="Ultimele " + str(Y) + " valori", command=grafic_ultimele, **stil).pack(pady=16)

fereastra.mainloop()
