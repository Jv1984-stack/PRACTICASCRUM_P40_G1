import tkinter as tk
from tkinter import messagebox
from datetime import datetime
import random

# ---------------------- BASE DE DATOS SIMULADA -------------------------
facturas_guardadas = {}

# ---------------------- CATÁLOGO -------------------------
catalogo = {
    "Laptop Lenovo 15”": 650.00,
    "Mouse Inalámbrico Logitech": 12.99,
    "Audífonos Bluetooth Sony": 29.90,
    "Monitor Samsung 24”": 145.50,
    "USB Kingston 64GB": 8.99,
    "Teclado Mecánico Redragon": 45.99,
    "Silla Gamer Reclinable": 199.00,
    "Smartphone Samsung A54": 380.00,
    "Cámara Web HD Logitech": 32.40,
    "Router TP-Link 5GHz": 28.70
}

carrito = []

# ---------------------- FUNCIONES -------------------------
def agregar_carrito():
    producto = lista_productos.get()
    if not producto:
        messagebox.showerror("Error", "Seleccione un producto.")
        return
    try:
        cantidad = int(entry_cantidad.get())
        if cantidad < 1:
            raise ValueError
    except ValueError:
        messagebox.showerror("Error", "Ingrese una cantidad válida.")
        return
    precio = catalogo[producto]
    total = precio * cantidad
    carrito.append((producto, cantidad, precio, total))
    lista_carrito.insert(tk.END, f"{producto} — ${precio:.2f} x{cantidad} → ${total:.2f}")
    entry_cantidad.delete(0, tk.END)

def generar_factura():
    if not carrito:
        messagebox.showerror("Error", "No hay productos en el carrito.")
        return
    cliente = entry_cliente.get()
    cedula = entry_cedula.get()
    direccion = entry_direccion.get()
    if not cliente or not cedula or not direccion:
        messagebox.showerror("Error", "Complete todos los datos del cliente.")
        return

    subtotal = sum(item[3] for item in carrito)
    iva = subtotal * 0.12
    total = subtotal + iva
    codigo = "FA-" + str(random.randint(10000, 99999))

    texto_factura.delete("1.0", tk.END)
    texto_factura.insert(tk.END, f"{'='*45}\n")
    texto_factura.insert(tk.END, f"FACTURA TECAMAZON\n")
    texto_factura.insert(tk.END, f"Código: {codigo}\n")
    texto_factura.insert(tk.END, f"Cliente: {cliente}\nCédula: {cedula}\nDirección: {direccion}\n")
    texto_factura.insert(tk.END, f"Fecha: {datetime.now().strftime('%d/%m/%Y')}\n")
    texto_factura.insert(tk.END, f"{'-'*45}\n")
    texto_factura.insert(tk.END, f"{'Producto':25}{'Precio':>8}{'Cant':>6}{'Total':>10}\n")
    texto_factura.insert(tk.END, f"{'-'*45}\n")
    for p in carrito:
        texto_factura.insert(tk.END, f"{p[0]:25}${p[2]:>7.2f}{p[1]:>6}${p[3]:>9.2f}\n")
    texto_factura.insert(tk.END, f"{'-'*45}\n")
    texto_factura.insert(tk.END, f"Subtotal: ${subtotal:.2f}\n")
    texto_factura.insert(tk.END, f"IVA 12%: ${iva:.2f}\n")
    texto_factura.insert(tk.END, f"TOTAL: ${total:.2f}\n")
    texto_factura.insert(tk.END, f"{'='*45}\n")

    facturas_guardadas[codigo] = texto_factura.get("1.0", tk.END)
    messagebox.showinfo("Factura Generada", f"Factura creada con código: {codigo}")

def buscar_factura():
    codigo = entry_buscar.get()
    if codigo in facturas_guardadas:
        texto_factura.delete("1.0", tk.END)
        texto_factura.insert(tk.END, facturas_guardadas[codigo])
    else:
        messagebox.showerror("Error", "No existe una factura con ese código.")

# ---------------------- INTERFAZ -------------------------
ventana = tk.Tk()
ventana.title("TecAmazon - Facturación")
ventana.geometry("1000x700")
ventana.config(bg="#F0F3F4")

# Encabezado
header = tk.Frame(ventana, bg="#146EB4", bd=0, relief=tk.RIDGE)
header.pack(fill=tk.X)
tk.Label(header, text="TecAmazon - Sistema de Facturación", font=("Arial", 20, "bold"), fg="white", bg="#146EB4").pack(pady=10)

# Datos cliente
frame_cliente = tk.LabelFrame(ventana, text="Datos del Cliente", font=("Arial", 12, "bold"), bg="#F0F3F4", bd=2, relief=tk.RIDGE, padx=10, pady=10)
frame_cliente.pack(pady=10, padx=20, fill=tk.X)

tk.Label(frame_cliente, text="Cliente:", bg="#F0F3F4").grid(row=0, column=0, sticky="w", padx=5, pady=5)
entry_cliente = tk.Entry(frame_cliente, width=30)
entry_cliente.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame_cliente, text="Cédula:", bg="#F0F3F4").grid(row=1, column=0, sticky="w", padx=5, pady=5)
entry_cedula = tk.Entry(frame_cliente, width=30)
entry_cedula.grid(row=1, column=1, padx=5, pady=5)

tk.Label(frame_cliente, text="Dirección:", bg="#F0F3F4").grid(row=2, column=0, sticky="w", padx=5, pady=5)
entry_direccion = tk.Entry(frame_cliente, width=30)
entry_direccion.grid(row=2, column=1, padx=5, pady=5)

# Catálogo y carrito
frame_carrito = tk.LabelFrame(ventana, text="Catálogo y Carrito", font=("Arial", 12, "bold"), bg="#F0F3F4", bd=2, relief=tk.RIDGE, padx=10, pady=10)
frame_carrito.pack(pady=10, padx=20, fill=tk.X)

lista_productos = tk.StringVar()
menu = tk.OptionMenu(frame_carrito, lista_productos, *catalogo.keys())
menu.config(width=40)
menu.grid(row=0, column=0, padx=5, pady=5)

tk.Label(frame_carrito, text="Cantidad:", bg="#F0F3F4").grid(row=0, column=1, padx=5, pady=5)
entry_cantidad = tk.Entry(frame_carrito, width=5)
entry_cantidad.grid(row=0, column=2, padx=5, pady=5)

tk.Button(frame_carrito, text="Agregar al Carrito", bg="#FF9900", fg="black", command=agregar_carrito).grid(row=0, column=3, padx=5, pady=5)

lista_carrito = tk.Listbox(frame_carrito, width=80, height=6, bd=2, relief=tk.RIDGE)
lista_carrito.grid(row=1, column=0, columnspan=4, pady=10)

# Botones factura
tk.Button(ventana, text="Generar Factura", bg="#146EB4", fg="white", font=("Arial", 12, "bold"), command=generar_factura).pack(pady=10)

# Buscar factura
frame_buscar = tk.Frame(ventana, bg="#F0F3F4")
frame_buscar.pack(pady=5)
tk.Label(frame_buscar, text="Buscar factura por código:", bg="#F0F3F4").grid(row=0, column=0, padx=5, pady=5)
entry_buscar = tk.Entry(frame_buscar, width=20)
entry_buscar.grid(row=0, column=1, padx=5, pady=5)
tk.Button(frame_buscar, text="Buscar", bg="#D5D9D9", command=buscar_factura).grid(row=0, column=2, padx=5, pady=5)

# Texto factura
texto_factura = tk.Text(ventana, width=110, height=15, bd=2, relief=tk.RIDGE)
texto_factura.pack(padx=20, pady=10)

ventana.mainloop()