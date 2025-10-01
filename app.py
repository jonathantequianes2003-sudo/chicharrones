from flask import Flask, render_template_string, request
import cmath

app = Flask(__name__)

html_template = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Calculadora de Ecuaciones Cuadráticas</title>
</head>
<body>
    <h2>Calculadora de raíces usando la chicharronera</h2>
    <form method="post">
        <label for="a">Coeficiente a:</label>
        <input type="number" step="any" name="a" required><br><br>
        <label for="b">Coeficiente b:</label>
        <input type="number" step="any" name="b" required><br><br>
        <label for="c">Coeficiente c:</label>
        <input type="number" step="any" name="c" required><br><br>
        <input type="submit" value="Calcular raíces">
    </form>
    {% if resultado %}
        <h3>Resultado:</h3>
        <p>{{ resultado }}</p>
    {% endif %}
</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def calcular_raices():
    resultado = None
    if request.method == 'POST':
        try:
            a = float(request.form['a'])
            b = float(request.form['b'])
            c = float(request.form['c'])
            if a == 0:
                resultado = "El coeficiente 'a' no puede ser cero en una ecuación cuadrática."
            else:
                discriminante = cmath.sqrt(b**2 - 4*a*c)
                x1 = (-b + discriminante) / (2*a)
                x2 = (-b - discriminante) / (2*a)
                resultado = f"Las raíces de la ecuación son: x1 = {x1}, x2 = {x2}"
        except ValueError:
            resultado = "Por favor, ingresa valores numéricos válidos."
    return render_template_string(html_template, resultado=resultado)

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000)
