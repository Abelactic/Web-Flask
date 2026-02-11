from flask import Flask, render_template, request, jsonify
import os
import json

from plots.graficasAD import (grafica_tipos, grafica_gen)

app = Flask(__name__)

# Ruta al archivo JSON
JSON_FILE = os.path.join(app.static_folder, 'json', 'registros.json')


@app.route('/', methods=['GET', 'POST'])
def inicio():
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        email = request.form.get('email')
        comentario = request.form.get('comentario')

        if nombre and email and comentario:
            # Cargar datos existentes o inicializar lista vacía
            if os.path.exists(JSON_FILE):
                with open(JSON_FILE, 'r') as f:
                    data = json.load(f)
            else:
                data = []

            # Agregar nuevo registro
            data.append({
                'nombre': nombre,
                'email': email,
                'comentario': comentario
            })

            # Guardar en JSON
            with open(JSON_FILE, 'w') as f:
                json.dump(data, f, indent=4)

            success = True
            mensaje = 'Registro guardado exitosamente.'
        else:
            success = False
            mensaje = 'Por favor, complete todos los campos.'

        # Si es una solicitud AJAX, devuelve JSON
        if request.headers.get('Accept') == 'application/json':
            return jsonify({'success': success, 'mensaje': mensaje})

        # De lo contrario, renderiza la plantilla (para compatibilidad)
        return render_template('inicio.html', mensaje=mensaje)

    return render_template('inicio.html')


@app.route('/pagina')
def pagina():
    img = grafica_tipos()
    gen = grafica_gen()
    return render_template('pagina2.html', img=img, gen=gen)


if __name__ == '__main__':
    app.run(debug=True)
