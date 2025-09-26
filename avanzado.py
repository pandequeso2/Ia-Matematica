import sympy as sp
import re
import math
import numpy as np
import matplotlib.pyplot as plt
from sympy import symbols, Function, Derivative, Eq, solve, integrate, exp, log, sin, cos, tan

# ===============================
# 1. CLASE IA BÁSICA (Existente)
# ===============================
class IAMatematicaBasica:
    def __init__(self):
        self.operaciones = {
            'suma': {'palabras': ['más', 'mas', 'sumado', 'agregar', '+'], 'func': lambda a, b: a + b},
            'resta': {'palabras': ['menos', 'restar', 'diferencia', '-'], 'func': lambda a, b: a - b},
            'multiplicacion': {'palabras': ['por', 'multiplicado', 'veces', 'producto', '*', 'x'], 'func': lambda a, b: a * b},
            'division': {'palabras': ['dividido', 'entre', 'sobre', '/'], 'func': lambda a, b: a / b if b != 0 else 'Error: División por cero'},
            'potencia': {'palabras': ['elevado', 'potencia', 'a la', '^'], 'func': lambda a, b: a ** b},
            'raiz': {'palabras': ['raíz', 'raiz'], 'func': lambda a, b: a ** (1/b) if b != 0 else 'Error'}
        }
    
    def extraer_numeros(self, texto):
        patron = r'-?\d+\.?\d*'
        numeros = re.findall(patron, texto)
        return [float(num) for num in numeros]
    
    def identificar_operacion(self, texto):
        texto = texto.lower()
        for op, datos in self.operaciones.items():
            for palabra in datos['palabras']:
                if palabra in texto:
                    return op
        return None
    
    def resolver(self, problema):
        problema = problema.lower()
        numeros = self.extraer_numeros(problema)
        if len(numeros) < 2:
            return "Error: No se encontraron suficientes números"
        
        operacion = self.identificar_operacion(problema)
        if not operacion:
            return "Error: No se pudo identificar la operación"
        
        try:
            resultado = self.operaciones[operacion]['func'](numeros[0], numeros[1])
            return f"Resultado: {numeros[0]} {self.obtener_simbolo(operacion)} {numeros[1]} = {resultado}"
        except Exception as e:
            return f"Error en el cálculo: {str(e)}"
    
    def obtener_simbolo(self, operacion):
        simbolos = {
            'suma': '+', 'resta': '-', 'multiplicacion': '×', 
            'division': '÷', 'potencia': '^', 'raiz': '√'
        }
        return simbolos.get(operacion, '?')

# ===============================
# 2. CLASE IA AVANZADA (Existente)
# ===============================
class IAAlgebraAvanzada:
    def __init__(self):
        self.x, self.y, self.z = sp.symbols('x y z')
        self.variables = {'x': self.x, 'y': self.y, 'z': self.z}
    
    def procesar_ecuacion(self, texto):
        texto = texto.lower()
        if '=' in texto:
            partes = texto.split('=')
            if len(partes) == 2:
                izquierda = partes[0].strip()
                derecha = partes[1].strip()
                return f"({izquierda}) - ({derecha})"
        return texto
    
    def texto_a_expresion(self, texto):
        try:
            texto = self.procesar_ecuacion(texto)
            texto = texto.replace(' ', '')
            texto = texto.replace('^', '**')
            texto = texto.replace('sen', 'sin')
            texto = re.sub(r'\bin\b', 'ln', texto)
            
            texto = re.sub(r'(\d)([xyz])', r'\1*\2', texto)
            texto = re.sub(r'([xyz])(\d)', r'\1*\2', texto)
            texto = re.sub(r'([xyz])([xyz])', r'\1*\2', texto)
            
            reemplazos = {
                'ecuacion': '', 'ecuación': '', 'resolver': '', 'resuelve': '',
                'derivada': '', 'derivar': '', 'deriva': '', 'integral': '', 
                'integrar': '', 'integra': '', 'limite': '', 'límite': '', 'lim': '',
                'defunción': '', 'defuncion': '', 'función': '', 'funcion': '',
                'de': '', 'para': '', 'la': '', 'el': '', 'cuandoxtiendea': '', 'cuandoxtiende': ''
            }
            
            for palabra, reemplazo in reemplazos.items():
                texto = texto.replace(palabra, reemplazo)
            
            if not texto.strip():
                raise ValueError("Texto vacío después de procesamiento")
                
            return sp.sympify(texto)
            
        except Exception as e:
            raise ValueError(f"No se pudo convertir '{texto}' a expresión: {str(e)}")
    
    def resolver_ecuacion(self, ecuacion_texto):
        try:
            expresion = self.texto_a_expresion(ecuacion_texto)
            soluciones = sp.solve(expresion, self.x)
            
            if soluciones:
                if len(soluciones) == 1:
                    return f"x = {sp.simplify(soluciones[0])}"
                else:
                    return f"Soluciones: {[sp.simplify(sol) for sol in soluciones]}"
            else:
                return "No hay solución real"
                
        except Exception as e:
            return f"Error resolviendo ecuación: {str(e)}"
    
    def derivar(self, funcion_texto):
        try:
            texto_limpio = funcion_texto.lower()
            if 'derivada' in texto_limpio and 'de' in texto_limpio:
                partes = texto_limpio.split('de')
                if len(partes) > 1:
                    funcion_texto = partes[1].strip()
            
            funcion = self.texto_a_expresion(funcion_texto)
            derivada = sp.diff(funcion, self.x)
            return f"d/dx({funcion}) = {sp.simplify(derivada)}"
            
        except Exception as e:
            return f"Error calculando derivada: {str(e)}"
    
    def integrar(self, funcion_texto):
        try:
            texto_limpio = funcion_texto.lower()
            if 'integral' in texto_limpio and 'de' in texto_limpio:
                partes = texto_limpio.split('de')
                if len(partes) > 1:
                    funcion_texto = partes[1].strip()
            
            funcion = self.texto_a_expresion(funcion_texto)
            integral = sp.integrate(funcion, self.x)
            return f"∫({funcion})dx = {sp.simplify(integral)} + C"
            
        except Exception as e:
            return f"Error calculando integral: {str(e)}"
    
    def analizar_problema(self, problema):
        problema = problema.lower()
        
        try:
            if any(palabra in problema for palabra in ['derivada', 'derivar', 'deriva']):
                return self.derivar(problema)
            elif any(palabra in problema for palabra in ['integral', 'integrar', 'integra']):
                return self.integrar(problema)
            elif any(palabra in problema for palabra in ['resolver', 'ecuación', 'ecuacion', '=']):
                return self.resolver_ecuacion(problema)
            else:
                if any(var in problema for var in ['x', 'y', 'z']):
                    return self.resolver_ecuacion(problema)
                else:
                    return "No se pudo identificar el tipo de problema"
                    
        except Exception as e:
            return f"Error al procesar el problema: {str(e)}"

# ===============================
# 3. CLASE MÉTODO DE EULER (NUEVA)
# ===============================
class MetodoEuler:
    def __init__(self):
        self.x, self.y = symbols('x y')
    
    def parsear_ecuacion_diferencial(self, texto):
        """Convierte texto a función para el método de Euler"""
        try:
            texto = texto.lower().replace(' ', '')
            
            # Extraer la función después de dy/dx =
            if 'dy/dx=' in texto:
                funcion_str = texto.split('dy/dx=')[1]
            elif "y'=" in texto:
                funcion_str = texto.split("y'=")[1]
            else:
                return None
            
            # Reemplazar notaciones
            funcion_str = funcion_str.replace('^', '**')
            funcion_str = funcion_str.replace('e', 'math.e')
            funcion_str = funcion_str.replace('pi', 'math.pi')
            
            return funcion_str
        except:
            return None
    
    def crear_funcion_python(self, funcion_str):
        """Crea una función Python ejecutable a partir del string"""
        try:
            # Crear función lambda que pueda evaluarse
            funcion_str = funcion_str.replace('math.', '')
            
            # Definir función segura para evaluación
            def f(x_val, y_val):
                # Reemplazar variables con valores numéricos
                expr = funcion_str.replace('x', str(x_val)).replace('y', str(y_val))
                # Evaluar de forma segura
                return eval(expr)
            
            return f
        except:
            return None
    
    def metodo_euler(self, ecuacion_texto, x0, y0, h, n_pasos):
        """Aplica el método de Euler para resolver EDO numéricamente"""
        try:
            # Parsear la ecuación diferencial
            funcion_str = self.parsear_ecuacion_diferencial(ecuacion_texto)
            if not funcion_str:
                return "No se pudo parsear la ecuación diferencial"
            
            # Crear función Python
            f = self.crear_funcion_python(funcion_str)
            if not f:
                return "No se pudo crear la función para evaluación"
            
            # Aplicar método de Euler
            resultados = []
            x = x0
            y = y0
            
            resultados.append(f"Paso 0: x = {x:.4f}, y = {y:.4f}")
            
            for i in range(1, n_pasos + 1):
                y_nuevo = y + h * f(x, y)
                x += h
                y = y_nuevo
                resultados.append(f"Paso {i}: x = {x:.4f}, y = {y:.4f}")
            
            return resultados
            
        except Exception as e:
            return f"Error en método de Euler: {str(e)}"
    
    def metodo_euler_mejorado(self, ecuacion_texto, x0, y0, h, n_pasos):
        """Método de Euler mejorado (Heun)"""
        try:
            funcion_str = self.parsear_ecuacion_diferencial(ecuacion_texto)
            if not funcion_str:
                return "No se pudo parsear la ecuación diferencial"
            
            f = self.crear_funcion_python(funcion_str)
            if not f:
                return "No se pudo crear la función para evaluación"
            
            resultados = []
            x = x0
            y = y0
            
            resultados.append(f"Paso 0: x = {x:.4f}, y = {y:.4f}")
            
            for i in range(1, n_pasos + 1):
                # Predictor (Euler simple)
                y_pred = y + h * f(x, y)
                
                # Corrector (Euler mejorado)
                y_nuevo = y + h * 0.5 * (f(x, y) + f(x + h, y_pred))
                
                x += h
                y = y_nuevo
                resultados.append(f"Paso {i}: x = {x:.4f}, y = {y:.4f}")
            
            return resultados
            
        except Exception as e:
            return f"Error en método de Euler mejorado: {str(e)}"
    
    def resolver_con_euler(self, problema, x0=0, y0=1, h=0.1, n_pasos=10, metodo='euler'):
        """Resuelve EDO usando método de Euler con parámetros personalizables"""
        try:
            problema = problema.lower()
            
            # Extraer parámetros del texto si están presentes
            if 'x0=' in problema or 'y0=' in problema or 'h=' in problema:
                # Buscar parámetros en el texto
                parametros = re.findall(r'([xy]0|h|n)=([\d\.]+)', problema)
                for param, valor in parametros:
                    if param == 'x0': x0 = float(valor)
                    elif param == 'y0': y0 = float(valor)
                    elif param == 'h': h = float(valor)
                    elif param == 'n': n_pasos = int(valor)
            
            # Determinar qué método usar
            if 'mejorado' in problema or 'heun' in problema:
                resultados = self.metodo_euler_mejorado(problema, x0, y0, h, n_pasos)
                metodo_usado = "Euler Mejorado (Heun)"
            else:
                resultados = self.metodo_euler(problema, x0, y0, h, n_pasos)
                metodo_usado = "Euler Simple"
            
            if isinstance(resultados, list):
                cabecera = f"=== MÉTODO DE {metodo_usado.upper()} ===\n"
                cabecera += f"Ecuación: {problema}\n"
                cabecera += f"Condiciones: x₀={x0}, y₀={y0}, h={h}, pasos={n_pasos}\n\n"
                return cabecera + "\n".join(resultados)
            else:
                return resultados
                
        except Exception as e:
            return f"Error resolviendo con Euler: {str(e)}"

# ===============================
# 4. CLASE IA ECUACIONES DIFERENCIALES (Mejorada)
# ===============================
class IAEcuacionesDiferenciales: