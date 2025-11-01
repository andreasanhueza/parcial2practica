from flask import Flask, request, jsonify
from flask_cors import CORS
import mysql.connector

app = Flask(__name__)
CORS(app)

def get_db():
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='12345678',  # profe esta es mi configuración de mi workbench, si usted tiene otro puerto o password acá va a quedar distinto
        database='barberia',
        port='3307'            # lo mismo que arriba, es para el mío que tiene puerto raro y contraseña
    )
    return conn

@app.route('/reserva', methods=['POST'])
def crear_reserva():
    data = request.json
    
    nombre = data.get('nombre')
    telefono = data.get('telefono')
    fecha = data.get('fecha')
    hora = data.get('hora')
    barbero = data.get('barbero')
    servicios = data.get('servicios')
    
    conn = get_db()
    cursor = conn.cursor()
    
    query = """
        INSERT INTO reservas (nombre, telefono, fecha, hora, barbero, servicios)
        VALUES (%s, %s, %s, %s, %s, %s)
    """
    
    cursor.execute(query, (nombre, telefono, fecha, hora, barbero, servicios))
    conn.commit()
    
    cursor.close()
    conn.close()
    
    return jsonify({'success': True, 'message': 'Reserva guardada exitosamente'})

if __name__ == '__main__':
    app.run(debug=True, port=5000)

