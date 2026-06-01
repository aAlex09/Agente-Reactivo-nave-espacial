# Version con aprendizaje de eventos
# Guarda este archivo y ejecútalo con: python main.py

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import random

class Agente:
    def __init__(self):
        self.reglas = {
            "Asteroide cercano": "Esquivar",
            "Combustible bajo": "Recargar",
            "Enemigo detectado": "Disparar",
            "Nave dañada": "Reparar",
            "Planeta cercano": "Aterrizar"
        }

    def reaccionar(self, evento):
        return self.reglas.get(evento, "Acción desconocida")

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Agente Reactivo Espacial")
        self.root.geometry("1100x700")
        self.root.configure(bg="black")

        self.agente = Agente()
        self.home = (420, 250)

        tk.Label(root,text="🚀 CENTRO DE CONTROL ESPACIAL",
                 bg="black",fg="cyan",
                 font=("Arial",20,"bold")).pack(pady=5)

        top = tk.Frame(root,bg="black")
        top.pack(fill="both",expand=True)

        self.canvas = tk.Canvas(top,width=750,height=500,bg="black")
        self.canvas.pack(side="left",fill="both",expand=True)

        self.panel = tk.Frame(top,bg="#202020",width=300)
        self.panel.pack(side="right",fill="y")

        self.crear_escena()
        self.crear_panel()

        self.bitacora = tk.Text(root,height=10,bg="black",fg="lime")
        self.bitacora.pack(fill="x")

        self.log("Sistema iniciado")

    def crear_escena(self):
        for _ in range(200):
            x = random.randint(0,740)
            y = random.randint(0,490)
            self.canvas.create_oval(x,y,x+2,y+2,fill="white",outline="white")

        self.canvas.create_text(110,40,text="🌍 PLANETA",fill="white")
        self.canvas.create_oval(50,60,170,180,fill="deepskyblue")

        self.canvas.create_text(650,40,text="🛰️ ESTACIÓN",fill="white")
        self.canvas.create_rectangle(600,70,700,150,fill="gray")

        x,y=self.home
        self.nave = self.canvas.create_polygon(
            x,y-25,x+25,y+20,x,y+5,x-25,y+20,
            fill="cyan"
        )
        self.nave_x=x
        self.nave_y=y

    def crear_panel(self):
        tk.Label(self.panel,text="Eventos",
                 bg="#202020",fg="white",
                 font=("Arial",14,"bold")).pack(pady=10)

        self.combo=ttk.Combobox(self.panel,state="readonly",width=25)
        self.combo["values"]=list(self.agente.reglas.keys())
        self.combo.current(0)
        self.combo.pack(pady=5)

        tk.Button(self.panel,text="Ejecutar",
                  command=self.ejecutar).pack(pady=5)

        tk.Button(self.panel,text="🎲 Aleatorio",
                  command=self.aleatorio).pack(pady=5)

        tk.Label(self.panel,text="🧠 Enseñar nuevo evento",
                 bg="#202020",fg="lightgreen",
                 font=("Arial",12,"bold")).pack(pady=(20,5))

        self.entry_evento = tk.Entry(self.panel,width=25)
        self.entry_evento.pack()

        self.entry_accion = tk.Entry(self.panel,width=25)
        self.entry_accion.pack(pady=3)

        tk.Button(self.panel,text="Aprender",
                  bg="lightgreen",
                  command=self.aprender_evento).pack(pady=5)

        self.estado=tk.Label(self.panel,text="Esperando evento...",
                             bg="#202020",fg="yellow",
                             wraplength=250)
        self.estado.pack(pady=20)

    def log(self,m):
        h=datetime.now().strftime("%H:%M:%S")
        self.bitacora.insert("end",f"[{h}] {m}\n")
        self.bitacora.see("end")

    def mover_suave(self, destino_x, destino_y):
        dx=(destino_x-self.nave_x)/20
        dy=(destino_y-self.nave_y)/20

        for _ in range(20):
            self.canvas.move(self.nave,dx,dy)
            self.root.update()
            self.root.after(50)

        self.nave_x=destino_x
        self.nave_y=destino_y

    def aprender_evento(self):
        evento = self.entry_evento.get().strip()
        accion = self.entry_accion.get().strip()

        if not evento or not accion:
            messagebox.showwarning("Error","Ingrese evento y acción")
            return

        self.agente.reglas[evento] = accion
        self.combo["values"] = list(self.agente.reglas.keys())

        self.log(f"🧠 Aprendido: {evento} -> {accion}")

        self.entry_evento.delete(0,tk.END)
        self.entry_accion.delete(0,tk.END)

        messagebox.showinfo("Aprendizaje",
                            f"Evento: {evento}\nAcción: {accion}")

    def ejecutar(self):
        evento=self.combo.get()
        accion=self.agente.reaccionar(evento)

        self.estado.config(text=f"{evento}\n➡ {accion}")

        if evento=="Asteroide cercano":
            self.log("☄️ Asteroide detectado")
            self.mover_suave(self.home[0]+80,self.home[1]-40)
            self.root.after(500)
            self.mover_suave(*self.home)
            self.log("☄️ Asteroide esquivado")

        elif evento=="Combustible bajo":
            self.log("⛽ Combustible bajo")
            self.mover_suave(650,200)
            self.log("🛰️ Recargando combustible")
            self.root.after(1000)
            self.mover_suave(*self.home)
            self.log("✅ Recarga completada")

        elif evento=="Enemigo detectado":
            self.log("👾 Enemigo detectado")

            enemigo=self.canvas.create_oval(
                self.nave_x-20,80,self.nave_x+20,120,
                fill="red"
            )

            laser=self.canvas.create_line(
                self.nave_x,self.nave_y-20,
                self.nave_x,120,
                fill="red",width=3
            )

            self.root.update()
            self.root.after(1200)

            self.canvas.delete(laser)

            boom=self.canvas.create_text(
                self.nave_x,100,text="💥",
                font=("Arial",25)
            )

            self.root.update()
            self.root.after(1000)

            self.canvas.delete(boom)
            self.canvas.delete(enemigo)

            self.log("💥 Enemigo destruido")

        elif evento=="Nave dañada":
            self.log("🔥 Daño detectado")

            fuego=self.canvas.create_text(
                self.nave_x,self.nave_y+40,
                text="🔥",font=("Arial",20)
            )

            self.root.update()
            self.root.after(1500)

            self.log("🔧 Reparando nave")

            self.root.after(1000)
            self.canvas.delete(fuego)

            self.log("✅ Reparación completada")

        elif evento=="Planeta cercano":
            self.log("🌍 Planeta detectado")
            self.mover_suave(120,130)
            self.log("🛬 Aterrizaje exitoso")

        else:
            self.log(f"📚 Evento personalizado: {evento}")
            self.log(f"🤖 Acción: {accion}")

    def aleatorio(self):
        evento=random.choice(list(self.agente.reglas.keys()))
        self.combo.set(evento)
        self.ejecutar()

root=tk.Tk()
App(root)
root.mainloop()
