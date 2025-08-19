# methods.py

def euler_mejorado(f, y0, t0, tf, h):
    t = t0
    y = y0
    resultados = [(t, y)]
    
    while t < tf:
        k1 = f(t, y)
        k2 = f(t + h, y + h * k1)
        y = y + (h / 2) * (k1 + k2)
        t += h
        resultados.append((t, y))
    
    return resultados


def runge_kutta4(f, y0, t0, tf, h):
    t = t0
    y = y0
    resultados = [(t, y)]
    
    while t < tf:
        k1 = f(t, y)
        k2 = f(t + h/2, y + h*k1/2)
        k3 = f(t + h/2, y + h*k2/2)
        k4 = f(t + h, y + h*k3)
        y = y + (h/6)*(k1 + 2*k2 + 2*k3 + k4)
        t += h
        resultados.append((t, y))
    
    return resultados
