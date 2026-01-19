import json
import os

ARCHIVO = "usuarios.json"

def cargar_datos():
    if not os.path.exists(ARCHIVO):
        return []
    with open(ARCHIVO, "r") as f:
        return json.load(f)

def guardar_datos(data):
    with open(ARCHIVO, "w") as f:
        json.dump(data, f, indent=4)

def crear_usuario():
    nombre = input("Nombre: ")
    email = input("Email: ")
    usuarios = cargar_datos()
    usuarios.append({"nombre": nombre, "email": email})
    guardar_datos(usuarios)

def listar_usuarios():
    for i, u in enumerate(cargar_datos()):
        print(f"{i} - {u['nombre']} ({u['email']})")

def actualizar_usuario():
    listar_usuarios()
    idx = int(input("Índice a actualizar: "))
    usuarios = cargar_datos()
    usuarios[idx]["nombre"] = input("Nuevo nombre: ")
    usuarios[idx]["email"] = input("Nuevo email: ")
    guardar_datos(usuarios)

def eliminar_usuario():
    listar_usuarios()
    idx = int(input("Índice a eliminar: "))
    usuarios = cargar_datos()
    usuarios.pop(idx)
    guardar_datos(usuarios)

def menu():
    while True:
        print("\n1.Crear 2.Listar 3.Actualizar 4.Eliminar 5.Salir")
        op = input("Opción: ")
        if op == "1": crear_usuario()
        elif op == "2": listar_usuarios()
        elif op == "3": actualizar_usuario()
        elif op == "4": eliminar_usuario()
        elif op == "5": break

menu()
