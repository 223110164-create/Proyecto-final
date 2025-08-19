# Aplicación Web para Resolución de Ecuaciones Diferenciales Ordinarias

## Descripción

Esta aplicación web interactiva permite resolver ecuaciones diferenciales ordinarias (EDOs) utilizando dos métodos numéricos: Euler Mejorado y Runge-Kutta de 4to orden. La aplicación facilita la visualización de resultados y el análisis comparativo entre ambos métodos.

## Características

- Resolución de EDOs mediante el método de Euler Mejorado
- Resolución de EDOs mediante el método de Runge-Kutta de 4to orden
- Comparación directa entre ambos métodos
- Visualización gráfica de resultados
- Cálculo de errores (cuando hay solución analítica disponible)
- Interfaz de usuario intuitiva y responsiva
- Soporte para ecuaciones personalizadas

## Métodos Implementados

### Método de Euler Mejorado

El método de Euler mejorado (también conocido como método de Heun) es un método de segundo orden para resolver ecuaciones diferenciales ordinarias. La fórmula utilizada es:

```
y_{n+1} = y_n + (h/2)(k_1 + k_2)
```

Donde:
- k_1 = f(t_n, y_n)
- k_2 = f(t_n + h, y_n + h·k_1)

### Método de Runge-Kutta de 4to orden

El método de Runge-Kutta de cuarto orden es uno de los métodos más utilizados para resolver ecuaciones diferenciales ordinarias debido a su precisión. La fórmula utilizada es:

```
y_{n+1} = y_n + (h/6)(k_1 + 2k_2 + 2k_3 + k_4)
```

Donde:
- k_1 = f(t_n, y_n)
- k_2 = f(t_n + h/2, y_n + h·k_1/2)
- k_3 = f(t_n + h/2, y_n + h·k_2/2)
- k_4 = f(t_n + h, y_n + h·k_3)

## Tecnologías Utilizadas

- **Backend**: Python con Flask
- **Frontend**: HTML, CSS, JavaScript
- **Visualización**: Chart.js

## Instalación y Ejecución

1. Clona este repositorio
2. Crea un entorno virtual: `python -m venv venv`
3. Activa el entorno virtual:
   - Windows: `venv\Scripts\activate`
   - Linux/Mac: `source venv/bin/activate`
4. Instala las dependencias: `pip install -r requirements.txt`
5. Ejecuta la aplicación: `python app.py`
6. Abre tu navegador en `http://localhost:5000`

## Estructura del Proyecto

```
├── app.py              # Aplicación principal Flask
├── methods.py          # Implementación de los métodos numéricos
├── static/             # Archivos estáticos
│   └── style.css       # Estilos CSS
├── templates/          # Plantillas HTML
│   ├── index.html      # Página principal
│   └── results.html    # Página de resultados
└── README.md           # Documentación
```

## Uso

1. En la página principal, selecciona una ecuación predefinida o ingresa una personalizada
2. Establece los parámetros de la simulación (condición inicial, intervalo, paso)
3. Selecciona el método a utilizar (o la comparación de ambos)
4. Haz clic en "Resolver" para obtener los resultados
5. Analiza los resultados numéricos y gráficos

## Ejemplos de Ecuaciones

- `y' = y - t² + 1` (Ecuación predeterminada)
- `y' = y` (Crecimiento exponencial, solución analítica: y = y₀·e^t)
- `y' = -y` (Oscilación, solución analítica: y = y₀·cos(t))

## Contribuciones

Las contribuciones son bienvenidas. Por favor, abre un issue para discutir los cambios propuestos.

## Licencia

Este proyecto está licenciado bajo la Licencia MIT.