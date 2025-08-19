from flask import Flask, render_template, request
from methods import euler_mejorado, runge_kutta4
import numpy as np
import math

app = Flask(__name__)

# Diccionario de ecuaciones predefinidas
ECUACIONES = {
    "default": {
        "func": lambda t, y: y - t**2 + 1,
        "texto": "y' = y - t² + 1"
    },
    "exponential": {
        "func": lambda t, y: y,
        "texto": "y' = y"
    },
    "oscillation": {
        "func": lambda t, y: -y,
        "texto": "y' = -y"
    }
}

# Ruta principal
@app.route("/")
def index():
    return render_template("index.html")

# Procesar formulario
@app.route("/solve", methods=["POST"])
def solve():
    # Obtenemos datos del formulario
    metodo = request.form["metodo"]
    y0 = float(request.form["y0"])
    t0 = float(request.form["t0"])
    tf = float(request.form["tf"])
    h = float(request.form["h"])
    ecuacion_seleccionada = request.form["ecuacion"]
    
    # Determinamos la función a utilizar
    if ecuacion_seleccionada == "custom":
        # Ecuación personalizada
        ecuacion_texto = request.form["custom_eq"]
        try:
            # Creamos una función lambda a partir del texto ingresado
            f = eval(f"lambda t, y: {ecuacion_texto}")
            # Probamos la función para verificar que sea válida
            f(0, 0)
            ecuacion_texto = f"y' = {ecuacion_texto}"
        except Exception as e:
            return render_template("index.html", error=f"Error en la ecuación: {str(e)}")
    else:
        # Ecuación predefinida
        f = ECUACIONES[ecuacion_seleccionada]["func"]
        ecuacion_texto = ECUACIONES[ecuacion_seleccionada]["texto"]
    
    # Ejecutamos el método seleccionado
    if metodo == "euler":
        resultados = euler_mejorado(f, y0, t0, tf, h)
        metodo_nombre = "Método de Euler Mejorado"
        comparacion = False
    elif metodo == "rk4":
        resultados = runge_kutta4(f, y0, t0, tf, h)
        metodo_nombre = "Método de Runge-Kutta 4"
        comparacion = False
    else:  # both - comparación
        resultados_euler = euler_mejorado(f, y0, t0, tf, h)
        resultados_rk4 = runge_kutta4(f, y0, t0, tf, h)
        
        # Usamos los resultados de RK4 como principales
        resultados = resultados_rk4
        metodo_nombre = "Comparación de Métodos"
        
        # Preparamos datos para comparación
        comparacion = True
        comparacion_datos = []
        
        # Aseguramos que ambos métodos tengan los mismos puntos t
        t_euler = [punto[0] for punto in resultados_euler]
        y_euler = [punto[1] for punto in resultados_euler]
        t_rk4 = [punto[0] for punto in resultados_rk4]
        y_rk4 = [punto[1] for punto in resultados_rk4]
        
        # Creamos los datos de comparación
        for i in range(len(t_rk4)):
            comparacion_datos.append((t_rk4[i], y_euler[i], y_rk4[i]))
        
        # Calculamos errores máximos (asumiendo RK4 como más preciso)
        error_euler = max([abs(y_rk4[i] - y_euler[i]) for i in range(len(y_rk4))])
        error_rk4 = 0  # Asumimos RK4 como referencia
    
    # Calculamos solución analítica si es posible (para ecuaciones conocidas)
    error_calculado = False
    errores = []
    solucion_analitica = None
    
    if ecuacion_seleccionada == "exponential":
        # Solución analítica: y = y0 * e^t
        solucion_analitica = lambda t: y0 * math.exp(t - t0)
        error_calculado = True
    elif ecuacion_seleccionada == "oscillation":
        # Solución analítica: y = y0 * cos(t)
        solucion_analitica = lambda t: y0 * math.cos(t - t0)
        error_calculado = True
    
    # Si tenemos solución analítica, calculamos errores
    if error_calculado and solucion_analitica:
        for t, y in resultados:
            y_exacto = solucion_analitica(t)
            errores.append(abs(y - y_exacto))
    
    # Preparamos los datos para la plantilla
    template_data = {
        "resultados": resultados,
        "metodo": metodo,
        "metodo_nombre": metodo_nombre,
        "ecuacion_texto": ecuacion_texto,
        "y0": y0,
        "t0": t0,
        "tf": tf,
        "h": h,
        "error_calculado": error_calculado,
        "errores": errores
    }
    
    # Añadimos datos de comparación si es necesario
    if comparacion:
        template_data.update({
            "comparacion": True,
            "comparacion_datos": comparacion_datos,
            "error_euler": error_euler,
            "error_rk4": error_rk4
        })
    
    return render_template("results.html", **template_data)

if __name__ == "__main__":
    app.run(debug=True)
