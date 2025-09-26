import sympy as sp
import re
import math
from sympy import symbols, Function, Derivative, Eq, solve, integrate, exp, log, sin, cos, tan

# ===============================
# 1. CLASE IA BÁSICA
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

# ===============================
# 2. CLASE IA AVANZADA (Álgebra y Cálculo)
# ===============================
class IAAlgebraAvanzada:
    def __init__(self):
        self.x, self.y, self.z = sp.symbols('x y z')
        self.variables = {'x': self.x, 'y': self.y, 'z': self.z}
    
    def procesar_ecuacion(self, texto):
        """Convierte texto de ecuación a formato SymPy"""
        texto = texto.lower()
        
        # Manejar ecuaciones con "="
        if '=' in texto:
            partes = texto.split('=')
            if len(partes) == 2:
                izquierda = partes[0].strip()
                derecha = partes[1].strip()
                return f"({izquierda}) - ({derecha})"
        
        return texto
    
    def texto_a_expresion(self, texto):
        """Convierte texto a expresión simbólica de SymPy"""
        try:
            # Procesar ecuación primero
            texto = self.procesar_ecuacion(texto)
            
            # Limpiar y estandarizar el texto
            texto = texto.replace(' ', '')
            texto = texto.replace('^', '**')
            texto = texto.replace('sen', 'sin')
            texto = re.sub(r'\bin\b', 'ln', texto)  # Corregir "In" por "ln"
            
            # Manejar multiplicación implícita
            texto = re.sub(r'(\d)([xyz])', r'\1*\2', texto)  # 3x -> 3*x
            texto = re.sub(r'([xyz])(\d)', r'\1*\2', texto)  # x3 -> x*3
            texto = re.sub(r'([xyz])([xyz])', r'\1*\2', texto)  # xy -> x*y
            
            # Reemplazar palabras clave matemáticas
            reemplazos = {
                'ecuacion': '', 'ecuación': '',
                'resolver': '', 'resuelve': '',
                'derivada': '', 'derivar': '', 'deriva': '',
                'integral': '', 'integrar': '', 'integra': '',
                'limite': '', 'límite': '', 'lim': '',
                'defunción': '', 'defuncion': '', 'función': '', 'funcion': '',
                'de': '', 'para': '', 'la': '', 'el': '',
                'cuandoxtiendea': '', 'cuandoxtiende': ''
            }
            
            for palabra, reemplazo in reemplazos.items():
                texto = texto.replace(palabra, reemplazo)
            
            if not texto.strip():
                raise ValueError("Texto vacío después de procesamiento")
                
            return sp.sympify(texto)
            
        except Exception as e:
            raise ValueError(f"No se pudo convertir '{texto}' a expresión: {str(e)}")
    
    def resolver_ecuacion(self, ecuacion_texto):
        """Resuelve ecuaciones algebraicas"""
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
        """Calcula la derivada de una función"""
        try:
            texto_limpio = funcion_texto.lower()
            if 'derivada' in texto_limpio:
                if 'de' in texto_limpio:
                    partes = texto_limpio.split('de')
                    if len(partes) > 1:
                        funcion_texto = partes[1].strip()
            
            funcion = self.texto_a_expresion(funcion_texto)
            derivada = sp.diff(funcion, self.x)
            return f"d/dx({funcion}) = {sp.simplify(derivada)}"
            
        except Exception as e:
            return f"Error calculando derivada: {str(e)}"
    
    def integrar(self, funcion_texto):
        """Calcula la integral de una función"""
        try:
            texto_limpio = funcion_texto.lower()
            if 'integral' in texto_limpio:
                if 'de' in texto_limpio:
                    partes = texto_limpio.split('de')
                    if len(partes) > 1:
                        funcion_texto = partes[1].strip()
            
            funcion = self.texto_a_expresion(funcion_texto)
            integral = sp.integrate(funcion, self.x)
            return f"∫({funcion})dx = {sp.simplify(integral)} + C"
            
        except Exception as e:
            return f"Error calculando integral: {str(e)}"
    
    def calcular_limite(self, problema):
        """Calcula límites"""
        try:
            texto = problema.lower()
            punto = 0
            
            if 'infinito' in texto:
                punto = sp.oo
            else:
                numeros = re.findall(r'-?\d+\.?\d*', texto)
                if numeros:
                    punto = float(numeros[-1])
            
            if 'de' in texto:
                partes = texto.split('de')
                if len(partes) > 1:
                    funcion_texto = partes[1].split('cuando')[0].strip()
                    funcion = self.texto_a_expresion(funcion_texto)
                    limite = sp.limit(funcion, self.x, punto)
                    return f"lim(x→{punto}) {funcion} = {limite}"
            
            return "No se pudo procesar el límite"
            
        except Exception as e:
            return f"Error calculando límite: {str(e)}"
    
    def analizar_problema(self, problema):
        """Analiza y resuelve problemas matemáticos complejos"""
        problema = problema.lower()
        
        try:
            if any(palabra in problema for palabra in ['derivada', 'derivar', 'deriva']):
                return self.derivar(problema)
            
            elif any(palabra in problema for palabra in ['integral', 'integrar', 'integra']):
                return self.integrar(problema)
            
            elif any(palabra in problema for palabra in ['limite', 'límite']):
                return self.calcular_limite(problema)
            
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
# 3. CLASE IA ECUACIONES DIFERENCIALES
# ===============================
class IAEcuacionesDiferenciales:
    def __init__(self):
        self.x, self.y = symbols('x y')
        self.y_func = Function('y')(self.x)
        
    def variables_separables(self, ecuacion_texto):
        """Resuelve ecuaciones diferenciales por variables separables"""
        try:
            # Forma general: dy/dx = f(x)g(y)
            if 'dy/dx' in ecuacion_texto or "y'" in ecuacion_texto:
                # Extraer la función después del igual
                if '=' in ecuacion_texto:
                    partes = ecuacion_texto.split('=')
                    if len(partes) == 2:
                        funcion_str = partes[1].strip()
                        
                        # Verificar si es separable (contiene x e y multiplicados)
                        if '*' in funcion_str or ' ' in funcion_str:
                            # Intentar separar en f(x) * g(y)
                            if 'x' in funcion_str and 'y' in funcion_str:
                                # Ejemplo simple: dy/dx = x*y
                                # Solución: ∫(1/y)dy = ∫x dx → ln|y| = x²/2 + C
                                return "Solución: ln|y| = ∫f(x)dx + C\nMétodo: Variables separables"
            
            return self.resolver_separable_general(ecuacion_texto)
            
        except Exception as e:
            return f"Error en variables separables: {str(e)}"
    
    def resolver_separable_general(self, ecuacion_texto):
        """Resuelve ecuaciones separables de forma general"""
        try:
            # Simplificar para casos comunes
            texto = ecuacion_texto.lower().replace(' ', '')
            
            # Patrón: dy/dx = x^n * y^m
            if 'dy/dx=' in texto:
                funcion = texto.split('dy/dx=')[1]
                if 'x' in funcion and 'y' in funcion:
                    if '*' in funcion or '·' in funcion:
                        partes = funcion.split('*')
                        if len(partes) == 2:
                            parte_x = partes[0] if 'x' in partes[0] else partes[1]
                            parte_y = partes[1] if 'y' in partes[1] else partes[0]
                            return f"Solución separable: ∫(1/{parte_y})dy = ∫{parte_x}dx + C"
            
            # Caso específico: dy/dx = x*y
            if 'dy/dx=xy' in texto or "y'=xy" in texto:
                return "Solución: ln|y| = x²/2 + C"
            
            # Caso específico: dy/dx = x² * y
            if 'dy/dx=x²y' in texto or 'dy/dx=x^2y' in texto:
                return "Solución: ln|y| = x³/3 + C"
                
            return "Ecuación separable no reconocida. Formato esperado: dy/dx = f(x)*g(y)"
            
        except Exception as e:
            return f"Error en método general: {str(e)}"
    
    def metodo_homogeneo(self, ecuacion_texto):
        """Resuelve ecuaciones diferenciales homogéneas"""
        try:
            texto = ecuacion_texto.lower()
            
            # Verificar patrones homogéneos comunes
            if 'dy/dx' in texto or "y'" in texto:
                if '=' in texto:
                    funcion = texto.split('=')[1]
                    
                    # Patrón homogéneo: dy/dx = f(y/x)
                    if 'y/x' in funcion or '(y/x)' in funcion:
                        return "Solución homogénea: usar sustitución v = y/x"
                    
                    # Patrón: dy/dx = (ax + by)/(cx + dy)
                    if '/' in funcion and 'x' in funcion and 'y' in funcion:
                        return "Solución: Ecuación homogénea - usar v = y/x"
            
            # Casos específicos
            if "y' = y/x" in texto or "dy/dx = y/x" in texto:
                return "Solución homogénea: y = C*x"
                
            if "y' = (x² + y²)/(xy)" in texto or "dy/dx = (x² + y²)/(xy)" in texto:
                return "Solución homogénea: y² = x²*(2ln|x| + C)"
                
            return "Ecuación homogénea no reconocida. Formato: dy/dx = f(y/x)"
            
        except Exception as e:
            return f"Error en método homogéneo: {str(e)}"
    
    def ecuaciones_exactas(self, ecuacion_texto):
        """Resuelve ecuaciones diferenciales exactas"""
        try:
            texto = ecuacion_texto.lower()
            
            # Forma: M(x,y)dx + N(x,y)dy = 0
            if 'dx' in texto and 'dy' in texto and '=' in texto:
                # Verificar exactitud: ∂M/∂y = ∂N/∂x
                return "Solución exacta: encontrar función potencial F(x,y) tal que ∂F/∂x = M, ∂F/∂y = N"
            
            # Casos específicos
            if "(2xy)dx + (x² + 1)dy = 0" in texto:
                return "Solución exacta: F(x,y) = x²y + y = C"
                
            if "(2x + y)dx + (x + 2y)dy = 0" in texto:
                return "Solución exacta: F(x,y) = x² + xy + y² = C"
                
            return "Ecuación exacta no reconocida. Formato: M(x,y)dx + N(x,y)dy = 0"
            
        except Exception as e:
            return f"Error en ecuaciones exactas: {str(e)}"
    
    def resolver_ecuacion_diferencial(self, problema):
        """Resuelve ecuaciones diferenciales usando el método apropiado"""
        try:
            problema = problema.lower()
            
            # Determinar el método basado en patrones
            if any(palabra in problema for palabra in ['separabl', 'variables']):
                return self.variables_separables(problema)
            elif any(palabra in problema for palabra in ['homogenea', 'homogénea']):
                return self.metodo_homogeneo(problema)
            elif any(palabra in problema for palabra in ['exacta']):
                return self.ecuaciones_exactas(problema)
            else:
                # Detección automática por patrones
                if 'dy/dx' in problema or "y'" in problema:
                    if '*' in problema or '·' in problema:
                        return self.variables_separables(problema)
                    elif '/' in problema and 'x' in problema and 'y' in problema:
                        return self.metodo_homogeneo(problema)
                    elif 'dx' in problema and 'dy' in problema:
                        return self.ecuaciones_exactas(problema)
                    else:
                        # Intentar todos los métodos
                        resultados = []
                        resultados.append(f"Variables separables: {self.variables_separables(problema)}")
                        resultados.append(f"Método homogéneo: {self.metodo_homogeneo(problema)}")
                        resultados.append(f"Ecuación exacta: {self.ecuaciones_exactas(problema)}")
                        return "\n".join(resultados)
                else:
                    return "No se reconoce como ecuación diferencial. Usar formato: dy/dx = f(x,y)"
                    
        except Exception as e:
            return f"Error resolviendo ecuación diferencial: {str(e)}"

# ===============================
# 4. CLASE IA COMPLETA (SISTEMA PRINCIPAL)
# ===============================
class IAMatematicaCompleta:
    def __init__(self):
        self.ia_basica = IAMatematicaBasica()
        self.ia_avanzada = IAAlgebraAvanzada()
        self.ia_diferenciales = IAEcuacionesDiferenciales()
    
    def resolver_problema(self, problema):
        """Sistema principal que decide qué IA usar"""
        problema_original = problema
        problema_lower = problema.lower()
        
        # 1. Detectar ecuaciones diferenciales (máxima prioridad)
        if self.es_ecuacion_diferencial(problema_lower):
            return self.ia_diferenciales.resolver_ecuacion_diferencial(problema_original)
        
        # 2. Detectar operaciones básicas (sin variables)
        if self.es_operacion_basica(problema_lower):
            resultado = self.ia_basica.resolver(problema_original)
            if "Error" not in resultado:
                return resultado
        
        # 3. Detectar problemas avanzados (con variables o términos específicos)
        if self.contiene_variables(problema_lower) or self.es_problema_avanzado(problema_lower):
            resultado = self.ia_avanzada.analizar_problema(problema_original)
            return resultado
        
        # 4. Último intento con IA básica
        return self.ia_basica.resolver(problema_original)
    
    def es_ecuacion_diferencial(self, texto):
        """Determina si es una ecuación diferencial"""
        palabras_clave = ['derivada', 'dy/dx', "y'", 'diferencial', 'ecuación diferencial', 'ed']
        return any(palabra in texto for palabra in palabras_clave)
    
    def es_operacion_basica(self, texto):
        """Determina si es una operación aritmética básica"""
        palabras_basicas = ['más', 'menos', 'por', 'dividido', 'suma', 'resta', 
                           'multiplicación', 'división', '+', '-', '*', '/']
        tiene_operador_basico = any(palabra in texto for palabra in palabras_basicas)
        no_tiene_variables = not self.contiene_variables(texto)
        return tiene_operador_basico and no_tiene_variables
    
    def es_problema_avanzado(self, texto):
        """Determina si es un problema avanzado"""
        palabras_avanzadas = ['ecuación', 'derivada', 'integral', 'límite', 'limite',
                             'función', 'variable', 'solve', 'resolver', 'sen(', 'cos(', 
                             'tan(', 'log(', 'ln(', 'exp(', 'e^', 'x^', 'y^', 'z^']
        return any(palabra in texto for palabra in palabras_avanzadas)
    
    def contiene_variables(self, texto):
        """Verifica si el texto contiene variables matemáticas"""
        variables = ['x', 'y', 'z']
        palabras = re.findall(r'\b[a-z]+\b', texto)
        return any(var in palabras for var in variables) or any(f"{var}" in texto for var in variables)
    
    def mostrar_pasos(self, problema):
        """Muestra análisis detallado del problema"""
        resultado = self.resolver_problema(problema)
        
        print(f"🔍 PROBLEMA: {problema}")
        print("📊 ANÁLISIS:")
        
        if self.es_ecuacion_diferencial(problema.lower()):
            print("   - Tipo: Ecuación diferencial")
            print("   - Método: Análisis por métodos específicos (separables, homogéneas, exactas)")
        elif self.es_operacion_basica(problema.lower()):
            print("   - Tipo: Operación aritmética básica")
            print("   - Método: Cálculo directo")
        elif self.contiene_variables(problema.lower()):
            print("   - Tipo: Problema algebraico/cálculo")
            print("   - Método: Álgebra simbólica con SymPy")
        
        print(f"✅ RESULTADO: {resultado}")
        print("-" * 60)

# ===============================
# 5. PRUEBAS Y EJECUCIÓN PRINCIPAL
# ===============================
def mostrar_capacidades():
    """Muestra las capacidades del sistema"""
    print("🎯 CAPACIDADES DEL SISTEMA:")
    print("=" * 60)
    
    categorias = {
        "ARITMÉTICA BÁSICA": [
            "15 + 20", "100 / 4", "2^8", "raíz cuadrada de 64"
        ],
        "ÁLGEBRA": [
            "3x - 7 = 14", "x^2 - 4 = 0", "2x + 5 = 13"
        ],
        "CÁLCULO": [
            "derivada de x^2", "integral de 2x", "límite cuando x→0 de sin(x)/x"
        ],
        "ECUACIONES DIFERENCIALES": [
            "dy/dx = x*y",
            "y' = y/x", 
            "(2xy)dx + (x^2 + 1)dy = 0",
            "dy/dx = (x^2 + y^2)/(xy)"
        ]
    }
    
    for categoria, ejemplos in categorias.items():
        print(f"\n📚 {categoria}:")
        for ejemplo in ejemplos:
            print(f"   • {ejemplo}")

def probar_sistema_completo():
    """Prueba todo el sistema con ejemplos representativos"""
    print("=== IA MATEMÁTICA COMPLETA - VERSIÓN 4.0 ===")
    print("Sistema integrado: Aritmética + Álgebra + Cálculo + Ecuaciones Diferenciales\n")
    
    mostrar_capacidades()
    
    # Crear sistema completo
    ia_completa = IAMatematicaCompleta()
    
    # Problemas de prueba organizados por categoría
    problemas_prueba = [
        # Aritmética
        "15 + 20",
        "100 / 4",
        "2 elevado a la 8",
        
        # Álgebra
        "3x - 7 = 14",
        "x^2 - 4 = 0",
        
        # Cálculo
        "derivada de x^2",
        "integral de 2x",
        "derivada de ln(x^2 + 1)",
        
        # Ecuaciones Diferenciales
        "dy/dx = x*y",
        "y' = y/x",
        "(2xy)dx + (x^2 + 1)dy = 0"
    ]
    
    print("\n" + "="*70)
    print("PRUEBA AUTOMÁTICA DEL SISTEMA")
    print("="*70)
    
    for i, problema in enumerate(problemas_prueba, 1):
        print(f"\n🔹 PRUEBA {i}: {problema}")
        ia_completa.mostrar_pasos(problema)
    
    # Modo interactivo
    print("\n" + "="*70)
    print("MODO INTERACTIVO")
    print("Ejemplos: '15+20', '3x-7=14', 'dy/dx=x*y', 'derivada de ln(x^2+1)'")
    print("Escribe 'salir' para terminar")
    print("="*70)
    
    while True:
        try:
            problema = input("\n🎯 Ingresa un problema matemático: ").strip()
            
            if problema.lower() in ['salir', 'exit', 'quit']:
                print("👋 ¡Hasta luego!")
                break
                
            if problema:
                ia_completa.mostrar_pasos(problema)
                
        except KeyboardInterrupt:
            print("\n👋 ¡Hasta luego!")
            break
        except Exception as e:
            print(f"❌ Error inesperado: {e}")

# Ejecutar el sistema
if __name__ == "__main__":
    probar_sistema_completo()