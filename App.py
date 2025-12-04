# app.py

import csv
import os
from flask import Flask, render_template, request, redirect, url_for

# Configuración básica de Flask
app = Flask(__name__)

# Nombre del archivo donde se guardarán las reservas
RESERVATIONS_FILE = 'reservations.csv'

# --- 1. Funciones de ayuda para CSV (¡DEBEN ESTAR AL INICIO!) ---

def initialize_csv():
    """Inicializa el archivo CSV si no existe, con sus encabezados."""
    if not os.path.exists(RESERVATIONS_FILE):
        with open(RESERVATIONS_FILE, mode='w', newline='') as file:
            writer = csv.writer(file)
            # Encabezados de las columnas
            writer.writerow(['Fecha', 'Hora', 'Cancha', 'Nombre', 'Email'])

def save_reservation(data):
    """Guarda una nueva reserva en el archivo CSV."""
    # Aseguramos que el archivo esté inicializado
    initialize_csv()
    
    # Abrimos el archivo en modo 'a' (append) para añadir la nueva fila
    with open(RESERVATIONS_FILE, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(data)

# --- 2. Rutas de la Aplicación ---

@app.route('/')
def home():
    """Ruta principal (Hero Section)."""
    # Maneja mensajes de éxito si vienen de una redirección
    message = request.args.get('message')
    return render_template('index.html', message=message)

@app.route('/servicios')
def servicios():
    """Ruta para la sección de Canchas y Tarifas."""
    return render_template('servicios.html')

@app.route('/testimonios')
def testimonios():
    """Ruta para la sección de Testimonios/Comunidad."""
    return render_template('testimonios.html')

@app.route('/reservar', methods=['GET', 'POST'])
def reservar():
    """
    Ruta para manejar el formulario de reservas.
    POST: Procesa la reserva y la guarda.
    """
    if request.method == 'POST':
        # Captura de datos del formulario
        fecha = request.form.get('fecha')
        hora = request.form.get('hora')
        cancha = request.form.get('cancha')
        nombre = request.form.get('nombre')
        email = request.form.get('email')
        
        # Validación simple
        if not all([fecha, hora, cancha, nombre, email]):
            # Vuelve a renderizar la página con un mensaje de error
            return render_template('reservar.html', error="Faltan campos obligatorios.")
        
        # Guardar en el archivo CSV
        reservation_data = [fecha, hora, cancha, nombre, email]
        save_reservation(reservation_data)
        
        # Redirigir al home con mensaje de éxito
        return redirect(url_for('home', message="¡Reserva exitosa! Revisa tu correo de confirmación."))

    # Si es GET, simplemente mostramos el formulario
    return render_template('reservar.html')


# --- 3. Ejecución de la Aplicación (Llama a la función que ya está definida) ---

if __name__ == '__main__':
    # Inicializar el CSV al iniciar la aplicación (si no existe)
    initialize_csv()
    # Ejecutar la aplicación en modo debug
    app.run(debug=True)