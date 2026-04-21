import math

def calcular_regresion(x, y):
    n = len(x)

    sum_x = sum(x)
    sum_y = sum(y)
    sum_xy = sum(x[i]*y[i] for i in range(n))
    sum_x2 = sum(xi**2 for xi in x)
    sum_y2 = sum(yi**2 for yi in y)

    b1 = (n*sum_xy - sum_x*sum_y) / (n*sum_x2 - sum_x**2)
    b0 = (sum_y - b1*sum_x) / n

    numerador = (n*sum_xy - sum_x*sum_y)
    denominador = math.sqrt((n*sum_x2 - sum_x**2) * (n*sum_y2 - sum_y**2))
    r = numerador / denominador

    r2 = r**2

    return b0, b1, r, r2


def predecir(b0, b1, xk):
    return b0 + b1 * xk