import re
import math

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
        """Extrae todos los números del texto, incluyendo decimales y negativos"""
        patron = r'-?\d+\.?\d*'
        numeros = re.findall(patron, texto)
        return [float(num) for num in numeros]
    
    def identificar_operacion(self, texto):
        """Identifica qué operación se solicita"""
        texto = texto.lower()
        for op, datos in self.operaciones.items():
            for palabra in datos['palabras']:
                if palabra in texto:
                    return op
        return None
    
    def resolver(self, problema):
        """Resuelve el problema matemático"""
        problema = problema.lower()
        
        # Extraer números
        numeros = self.extraer_numeros(problema)
        if len(numeros) < 2:
            return "Error: No se encontraron suficientes números"
        
        # Identificar operación
        operacion = self.identificar_operacion(problema)
        if not operacion:
            return "Error: No se pudo identificar la operación"
        
        # Ejecutar operación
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

# Pruebas básicas
if __name__ == "__main__":
    ia = IAMatematicaBasica()
    
    pruebas = [
        "¿Cuánto es 15 más 27?",
        "Calcula 100 menos 45",
        "¿Cuál es el resultado de 8 por 9?",
        "Divide 144 entre 12",
        "Eleva 2 a la 8",
        "Raíz cuadrada de 64 (usa 2 como exponente)"
    ]
    
    for prueba in pruebas:
        print(f"Problema: {prueba}")
        print(ia.resolver(prueba))
        print("-" * 50)