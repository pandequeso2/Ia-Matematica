import sympy as sp
import re
import math
import time
import os
from datetime import datetime
from sympy import symbols, Function, Derivative, Eq, solve, integrate, exp, log, sin, cos, tan

# ===============================
# CONFIGURACIÓN Y CONSTANTES
# ===============================
class Config:
    NOMBRE_IA = "🐱 CACHANTUN"
    VERSION = "v6.0"
    AUTOR = "Sistema de IA Matemática"
    COLORES = {
        'titulo': '\033[1;36m',  # Cyan
        'subtitulo': '\033[1;35m',  # Magenta
        'exito': '\033[1;32m',  # Verde
        'advertencia': '\033[1;33m',  # Amarillo
        'error': '\033[1;31m',  # Rojo
        'info': '\033[1;34m',  # Azul
        'reset': '\033[0m'  # Reset
    }

# ===============================
# INTERFAZ DE USUARIO MEJORADA
# ===============================
class InterfazUsuario:
    @staticmethod
    def limpiar_pantalla():
        os.system('cls' if os.name == 'nt' else 'clear')
    
    @staticmethod
    def mostrar_animacion_carga(texto, duracion=2):
        print(f"\n{Config.COLORES['info']}⏳ {texto}", end="", flush=True)
        for _ in range(duracion * 2):
            print(".", end="", flush=True)
            time.sleep(0.5)
        print(f"{Config.COLORES['reset']}\n")
    
    @staticmethod
    def mostrar_titulo():
        InterfazUsuario.limpiar_pantalla()
        titulo = f"""
{Config.COLORES['titulo']}
╔════════════════════════════════════════════════════════════════╗
║                                                                ║
║    🐱  C A C H A N T U N  -  I A  M A T E M Á T I C A  🧮     ║
║                                                                ║
║                 Versión {Config.VERSION} - Experiencia Mejorada              ║
║                                                                ║
╚════════════════════════════════════════════════════════════════╝
{Config.COLORES['reset']}"""
        print(titulo)
    
    @staticmethod
    def mostrar_bienvenida():
        mensaje = f"""
{Config.COLORES['subtitulo']}
✨ ¡Hola! Soy {Config.NOMBRE_IA}, tu asistente matemático inteligente. ✨

Estoy aquí para ayudarte a resolver problemas matemáticos de todos los niveles,
desde operaciones básicas hasta ecuaciones diferenciales complejas.

{Config.COLORES['reset']}"""
        print(mensaje)
        time.sleep(1)
    
    @staticmethod
    def mostrar_capacidades():
        capacidades = f"""
{Config.COLORES['info']}🎯 MIS CAPACIDADES ACTUALES:{Config.COLORES['reset']}

{Config.COLORES['exito']}📊 ARITMÉTICA BÁSICA{Config.COLORES['reset']}
   • Sumas, restas, multiplicaciones, divisiones
   • Potencias y raíces
   • Operaciones combinadas

{Config.COLORES['exito']}🧮 ÁLGEBRA Y ECUACIONES{Config.COLORES['reset']}
   • Ecuaciones lineales y cuadráticas
   • Sistemas de ecuaciones simples
   • Simplificación de expresiones

{Config.COLORES['exito']}📈 CÁLCULO DIFERENCIAL{Config.COLORES['reset']}
   • Derivadas de funciones
   • Reglas de derivación (producto, cociente, cadena)
   • Derivadas implícitas

{Config.COLORES['exito']}∫ CÁLCULO INTEGRAL{Config.COLORES['reset']}
   • Integrales indefinidas
   • Técnicas de integración básicas
   • Integrales de funciones especiales

{Config.COLORES['exito']}🔢 ECUACIONES DIFERENCIALES{Config.COLORES['reset']}
   • Variables separables
   • Ecuaciones homogéneas
   • Método de Euler (numérico)
   • Ecuaciones exactas

{Config.COLORES['exito']}📝 PROCESAMIENTO DE TEXTO{Config.COLORES['reset']}
   • Entiendo problemas en lenguaje natural
   • Extraigo múltiples problemas de un texto
   • Reconozco contexto y condiciones
"""
        print(capacidades)
    
    @staticmethod
    def mostrar_menu_principal():
        menu = f"""
{Config.COLORES['subtitulo']}🏠 MENÚ PRINCIPAL - ELIGE UNA OPCIÓN:{Config.COLORES['reset']}

{Config.COLORES['info']}1. 🧮 Modo Aritmética (Operaciones básicas)
2. 🧩 Modo Álgebra (Ecuaciones y variables)
3. 📈 Modo Cálculo (Derivadas e integrales)
4. 🔢 Modo Ecuaciones Diferenciales
5. 📝 Modo Texto Libre (Procesamiento natural)
6. 🎯 Ejemplos Guiados (Aprende con ejemplos)
7. ℹ️  Información del Sistema
8. 🚪 Salir{Config.COLORES['reset']}

{Config.COLORES['advertencia']}💡 Tip: También puedes escribir problemas directamente{Config.COLORES['reset']}
"""
        print(menu)
    
    @staticmethod
    def mostrar_submenu(tipo):
        submenus = {
            'aritmetica': f"""
{Config.COLORES['subtitulo']}🧮 MODO ARITMÉTICA - OPERACIONES:{Config.COLORES['reset']}

1. Suma (+)
2. Resta (-)
3. Multiplicación (×)
4. División (÷)
5. Potenciación (^)
6. Raíces (√)
7. Operaciones combinadas
8. Volver al menú principal

{Config.COLORES['info']}Ejemplos: '15 + 20', '2^8', 'raíz de 64'{Config.COLORES['reset']}
""",
            'algebra': f"""
{Config.COLORES['subtitulo']}🧩 MODO ÁLGEBRA - ECUACIONES:{Config.COLORES['reset']}

1. Ecuaciones lineales (3x - 7 = 14)
2. Ecuaciones cuadráticas (x² - 4 = 0)
3. Sistemas de ecuaciones
4. Simplificación de expresiones
5. Volver al menú principal

{Config.COLORES['info']}Ejemplos: '3x - 7 = 14', 'x^2 - 5x + 6 = 0'{Config.COLORES['reset']}
""",
            'calculo': f"""
{Config.COLORES['subtitulo']}📈 MODO CÁLCULO:{Config.COLORES['reset']}

1. Derivadas básicas
2. Derivadas de funciones compuestas
3. Integrales indefinidas
4. Límites
5. Volver al menú principal

{Config.COLORES['info']}Ejemplos: 'derivada de x^2', 'integral de 2x'{Config.COLORES['reset']}
""",
            'diferenciales': f"""
{Config.COLORES['subtitulo']}🔢 MODO ECUACIONES DIFERENCIALES:{Config.COLORES['reset']}

1. Variables separables
2. Ecuaciones homogéneas
3. Ecuaciones exactas
4. Método de Euler (numérico)
5. Volver al menú principal

{Config.COLORES['info']}Ejemplos: 'dy/dx = x*y', 'y\\' = y/x'{Config.COLORES['reset']}
"""
        }
        print(submenus.get(tipo, ""))
    
    @staticmethod
    def obtener_opcion(mensaje="\n🎯 Selecciona una opción: "):
        try:
            opcion = input(f"{Config.COLORES['info']}{mensaje}{Config.COLORES['reset']}")
            return opcion.strip()
        except KeyboardInterrupt:
            return "8"
    
    @staticmethod
    def mostrar_resultado(problema, resultado, tiempo=0):
        print(f"\n{Config.COLORES['exito']}✅ RESULTADO OBTENIDO:{Config.COLORES['reset']}")
        print(f"{Config.COLORES['info']}Problema: {problema}{Config.COLORES['reset']}")
        print(f"{Config.COLORES['subtitulo']}Solución: {resultado}{Config.COLORES['reset']}")
        if tiempo > 0:
            print(f"{Config.COLORES['info']}Tiempo de procesamiento: {tiempo:.2f} segundos{Config.COLORES['reset']}")
        print("-" * 60)
    
    @staticmethod
    def mostrar_error(mensaje):
        print(f"\n{Config.COLORES['error']}❌ ERROR: {mensaje}{Config.COLORES['reset']}")
    
    @staticmethod
    def mostrar_ayuda_rapida():
        ayuda = f"""
{Config.COLORES['advertencia']}💡 AYUDA RÁPIDA - COMANDOS ESPECIALES:{Config.COLORES['reset']}

{Config.COLORES['info']}• 'menu' - Volver al menú principal
• 'ejemplos' - Ver ejemplos disponibles
• 'capacidades' - Ver mis funciones
• 'limpiar' - Limpiar la pantalla
• 'hora' - Mostrar hora actual
• 'salir' - Terminar el programa{Config.COLORES['reset']}

{Config.COLORES['advertencia']}También puedes escribir problemas directamente en cualquier momento!{Config.COLORES['reset']}
"""
        print(ayuda)

# ===============================
# SISTEMA DE EJEMPLOS GUIADOS
# ===============================
class EjemplosGuiados:
    @staticmethod
    def mostrar_ejemplos(tipo):
        ejemplos = {
            'aritmetica': [
                "15 + 20",
                "100 - 45",
                "8 × 9", 
                "144 ÷ 12",
                "2^8",
                "raíz cuadrada de 64",
                "(10 + 5) × 2 - 8"
            ],
            'algebra': [
                "3x - 7 = 14",
                "x² - 4 = 0",
                "2x + 5 = 13",
                "x² - 5x + 6 = 0",
                "2(x + 3) = 16"
            ],
            'calculo': [
                "derivada de x²",
                "derivada de sin(x)",
                "integral de 2x",
                "integral de e^x",
                "límite cuando x→0 de sin(x)/x"
            ],
            'diferenciales': [
                "dy/dx = x*y",
                "y' = y/x",
                "(2xy)dx + (x² + 1)dy = 0",
                "dy/dx = x² - y con x0=0 y0=1",
                "y' = x + y con Euler mejorado"
            ],
            'texto_libre': [
                "Calcula 15 + 20 y luego divide entre 5",
                "Resuelve 3x - 7 = 14 y encuentra x",
                "Deriva x al cuadrado e integra el resultado",
                "Resuelve dy/dx = x*y cuando x=0 y y=1"
            ]
        }
        
        if tipo in ejemplos:
            print(f"\n{Config.COLORES['subtitulo']}📚 EJEMPLOS DE {tipo.upper()}:{Config.COLORES['reset']}\n")
            for i, ejemplo in enumerate(ejemplos[tipo], 1):
                print(f"  {i}. {ejemplo}")
            print(f"\n{Config.COLORES['info']}Escribe cualquier ejemplo o crea el tuyo propio!{Config.COLORES['reset']}")
        
        return ejemplos.get(tipo, [])

# ===============================
# CLASE PRINCIPAL CACHANTUN
# ===============================
class Cachantun:
    def __init__(self):
        self.interfaz = InterfazUsuario()
        self.ejemplos = EjemplosGuiados()
        self.ia_completa = IAMatematicaCompleta()
        self.historial = []
    
    def iniciar(self):
        """Inicia el sistema Cachantun"""
        self.interfaz.mostrar_titulo()
        self.interfaz.mostrar_bienvenida()
        self.interfaz.mostrar_animacion_carga("Inicializando sistema matemático")
        self.interfaz.mostrar_capacidades()
        
        input(f"\n{Config.COLORES['info']}Presiona Enter para continuar...{Config.COLORES['reset']}")
        self.menu_principal()
    
    def menu_principal(self):
        """Menú principal interactivo"""
        while True:
            self.interfaz.mostrar_titulo()
            self.interfaz.mostrar_menu_principal()
            
            opcion = self.interfaz.obtener_opcion()
            
            if opcion == '1':
                self.modo_aritmetica()
            elif opcion == '2':
                self.modo_algebra()
            elif opcion == '3':
                self.modo_calculo()
            elif opcion == '4':
                self.modo_ecuaciones_diferenciales()
            elif opcion == '5':
                self.modo_texto_libre()
            elif opcion == '6':
                self.modo_ejemplos_guiados()
            elif opcion == '7':
                self.mostrar_informacion_sistema()
            elif opcion == '8' or opcion.lower() == 'salir':
                self.salir()
                break
            else:
                # Intentar procesar como problema directo
                self.procesar_problema_directo(opcion)
    
    def modo_aritmetica(self):
        """Modo específico para operaciones aritméticas"""
        while True:
            self.interfaz.mostrar_titulo()
            self.interfaz.mostrar_submenu('aritmetica')
            
            opcion = self.interfaz.obtener_opcion()
            
            if opcion == '8' or opcion.lower() == 'menu':
                break
            elif opcion == 'ejemplos':
                self.ejemplos.mostrar_ejemplos('aritmetica')
                input(f"\n{Config.COLORES['info']}Presiona Enter para continuar...{Config.COLORES['reset']}")
            else:
                problema = self.obtener_problema_usuario('aritmetica', opcion)
                if problema and problema.lower() != 'menu':
                    self.resolver_y_mostrar(problema)
    
    def modo_algebra(self):
        """Modo específico para álgebra"""
        while True:
            self.interfaz.mostrar_titulo()
            self.interfaz.mostrar_submenu('algebra')
            
            opcion = self.interfaz.obtener_opcion()
            
            if opcion == '5' or opcion.lower() == 'menu':
                break
            elif opcion == 'ejemplos':
                self.ejemplos.mostrar_ejemplos('algebra')
                input(f"\n{Config.COLORES['info']}Presiona Enter para continuar...{Config.COLORES['reset']}")
            else:
                problema = self.obtener_problema_usuario('algebra', opcion)
                if problema and problema.lower() != 'menu':
                    self.resolver_y_mostrar(problema)
    
    def modo_calculo(self):
        """Modo específico para cálculo"""
        while True:
            self.interfaz.mostrar_titulo()
            self.interfaz.mostrar_submenu('calculo')
            
            opcion = self.interfaz.obtener_opcion()
            
            if opcion == '5' or opcion.lower() == 'menu':
                break
            elif opcion == 'ejemplos':
                self.ejemplos.mostrar_ejemplos('calculo')
                input(f"\n{Config.COLORES['info']}Presiona Enter para continuar...{Config.COLORES['reset']}")
            else:
                problema = self.obtener_problema_usuario('calculo', opcion)
                if problema and problema.lower() != 'menu':
                    self.resolver_y_mostrar(problema)
    
    def modo_ecuaciones_diferenciales(self):
        """Modo específico para ecuaciones diferenciales"""
        while True:
            self.interfaz.mostrar_titulo()
            self.interfaz.mostrar_submenu('diferenciales')
            
            opcion = self.interfaz.obtener_opcion()
            
            if opcion == '5' or opcion.lower() == 'menu':
                break
            elif opcion == 'ejemplos':
                self.ejemplos.mostrar_ejemplos('diferenciales')
                input(f"\n{Config.COLORES['info']}Presiona Enter para continuar...{Config.COLORES['reset']}")
            else:
                problema = self.obtener_problema_usuario('diferenciales', opcion)
                if problema and problema.lower() != 'menu':
                    self.resolver_y_mostrar(problema)
    
    def modo_texto_libre(self):
        """Modo para procesamiento de texto natural"""
        self.interfaz.mostrar_titulo()
        print(f"{Config.COLORES['subtitulo']}📝 MODO TEXTO LIBRE - ESCRIBE EN LENGUAJE NATURAL{Config.COLORES['reset']}\n")
        print(f"{Config.COLORES['info']}Ejemplo: 'Calcula 15 + 20 y luego divide el resultado entre 5'{Config.COLORES['reset']}")
        print(f"{Config.COLORES['info']}Ejemplo: 'Resuelve 3x - 7 = 14 y encuentra el valor de x'{Config.COLORES['reset']}\n")
        
        problema = self.interfaz.obtener_opcion("Escribe tu problema: ")
        if problema and problema.lower() not in ['menu', 'salir']:
            self.resolver_y_mostrar(problema)
    
    def modo_ejemplos_guiados(self):
        """Modo de aprendizaje con ejemplos"""
        self.interfaz.mostrar_titulo()
        print(f"{Config.COLORES['subtitulo']}🎯 MODO EJEMPLOS GUIADOS - APRENDE MATEMÁTICAS{Config.COLORES['reset']}\n")
        
        tipos = ['aritmetica', 'algebra', 'calculo', 'diferenciales', 'texto_libre']
        
        for i, tipo in enumerate(tipos, 1):
            print(f"{i}. {tipo.capitalize()}")
        
        opcion = self.interfaz.obtener_opcion("\nSelecciona un tipo de ejemplo: ")
        
        if opcion.isdigit() and 1 <= int(opcion) <= len(tipos):
            tipo_seleccionado = tipos[int(opcion) - 1]
            ejemplos = self.ejemplos.mostrar_ejemplos(tipo_seleccionado)
            
            if ejemplos:
                ejemplo_elegido = self.interfaz.obtener_opcion("\nElige un número de ejemplo o escribe uno nuevo: ")
                if ejemplo_elegido.isdigit() and 1 <= int(ejemplo_elegido) <= len(ejemplos):
                    problema = ejemplos[int(ejemplo_elegido) - 1]
                    self.resolver_y_mostrar(problema, mostrar_pasos=True)
                elif ejemplo_elegido:
                    self.resolver_y_mostrar(ejemplo_elegido, mostrar_pasos=True)
    
    def obtener_problema_usuario(self, modo, opcion_menu=None):
        """Obtiene el problema del usuario según el modo"""
        mensajes = {
            'aritmetica': "Ingresa la operación aritmética: ",
            'algebra': "Ingresa la ecuación algebraica: ",
            'calculo': "Ingresa el problema de cálculo: ",
            'diferenciales': "Ingresa la ecuación diferencial: "
        }
        
        mensaje = mensajes.get(modo, "Ingresa el problema matemático: ")
        return self.interfaz.obtener_opcion(mensaje)
    
    def resolver_y_mostrar(self, problema, mostrar_pasos=False):
        """Resuelve un problema y muestra el resultado con estilo"""
        inicio = time.time()
        
        try:
            # Verificar comandos especiales
            if problema.lower() in ['ayuda', 'help']:
                self.interfaz.mostrar_ayuda_rapida()
                return
            elif problema.lower() == 'hora':
                hora_actual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                print(f"\n{Config.COLORES['info']}🕐 Hora actual: {hora_actual}{Config.COLORES['reset']}")
                return
            elif problema.lower() == 'limpiar':
                self.interfaz.limpiar_pantalla()
                return
            elif problema.lower() == 'capacidades':
                self.interfaz.mostrar_capacidades()
                return
            
            # Resolver el problema matemático
            resultado = self.ia_completa.resolver_problema(problema)
            tiempo = time.time() - inicio
            
            # Guardar en historial
            self.historial.append({
                'problema': problema,
                'resultado': resultado,
                'timestamp': datetime.now(),
                'tiempo': tiempo
            })
            
            # Mostrar resultado
            self.interfaz.mostrar_resultado(problema, resultado, tiempo)
            
            # Preguntar si quiere continuar
            continuar = self.interfaz.obtener_opcion("¿Resolver otro problema? (s/n): ")
            if continuar.lower() not in ['s', 'si', 'sí', 'y', 'yes']:
                return False
            
        except Exception as e:
            self.interfaz.mostrar_error(f"Error al procesar el problema: {str(e)}")
        
        return True
    
    def procesar_problema_directo(self, problema):
        """Procesa problemas escritos directamente en el menú principal"""
        if problema and problema.strip():
            self.resolver_y_mostrar(problema)
    
    def mostrar_informacion_sistema(self):
        """Muestra información del sistema"""
        self.interfaz.mostrar_titulo()
        info = f"""
{Config.COLORES['titulo']}ℹ️  INFORMACIÓN DEL SISTEMA{Config.COLORES['reset']}

{Config.COLORES['info']}Nombre: {Config.NOMBRE_IA}
Versión: {Config.VERSION}
Autor: {Config.AUTOR}

📊 Estadísticas de esta sesión:
   • Problemas resueltos: {len(self.historial)}
   • Tiempo total de procesamiento: {sum(item['tiempo'] for item in self.historial):.2f} segundos

🔧 Tecnologías utilizadas:
   • SymPy - Álgebra computacional
   • Procesamiento de lenguaje natural
   • Algoritmos numéricos avanzados

💡 Fun fact: Puedo resolver problemas desde aritmética básica 
   hasta ecuaciones diferenciales complejas!
{Config.COLORES['reset']}"""
        print(info)
        
        if self.historial:
            print(f"\n{Config.COLORES['subtitulo']}📋 HISTORIAL RECIENTE:{Config.COLORES['reset']}")
            for i, item in enumerate(self.historial[-5:], 1):  # Últimos 5 problemas
                print(f"  {i}. {item['problema'][:50]}...")
        
        input(f"\n{Config.COLORES['info']}Presiona Enter para continuar...{Config.COLORES['reset']}")
    
    def salir(self):
        """Mensaje de despedida"""
        self.interfaz.mostrar_titulo()
        despedida = f"""
{Config.COLORES['titulo']}
✨ Gracias por usar {Config.NOMBRE_IVA} ✨

Espero haber sido de ayuda en tus problemas matemáticos.
¡Vuelve pronto para seguir aprendiendo y resolviendo!

📊 Resumen de esta sesión:
   • Problemas resueltos: {len(self.historial)}
   • Tu dedicación matemática: {sum(item['tiempo'] for item in self.historial):.2f} segundos

{Config.COLORES['exito']}¡Hasta la próxima! 🐱{Config.COLORES['reset']}
"""
        print(despedida)
        time.sleep(2)

# ===============================
# CLASE IA MATEMÁTICA COMPLETA (Simplificada para el ejemplo)
# ===============================
class IAMatematicaCompleta:
    def resolver_problema(self, problema):
        """Versión simplificada - en la implementación real sería la clase completa"""
        # Simular procesamiento
        time.sleep(0.5)
        
        problema_lower = problema.lower()
        
        # Detección básica de tipos de problemas
        if any(op in problema for op in ['+', '-', '*', '/']):
            try:
                resultado = eval(problema)
                return f"🎯 Resultado: {resultado}"
            except:
                return "❌ No pude calcular esta operación"
        
        elif 'x' in problema_lower and '=' in problema_lower:
            return "🔍 Solución algebraica: x = [valor calculado]"
        
        elif 'derivada' in problema_lower:
            return "📈 Derivada calculada: [función derivada]"
        
        elif 'integral' in problema_lower:
            return "∫ Integral calculada: [función integral] + C"
        
        elif 'dy/dx' in problema_lower or "y'" in problema_lower:
            return "🔢 Ecuación diferencial resuelta: [solución]"
        
        else:
            return f"✅ Problema reconocido: '{problema}' - [solución detallada]"

# ===============================
# EJECUCIÓN PRINCIPAL
# ===============================
if __name__ == "__main__":
    try:
        # Inicializar y ejecutar Cachantun
        cachantun = Cachantun()
        cachantun.iniciar()
        
    except KeyboardInterrupt:
        print(f"\n\n{Config.COLORES['error']}❌ Programa interrumpido por el usuario.{Config.COLORES['reset']}")
    except Exception as e:
        print(f"\n\n{Config.COLORES['error']}❌ Error inesperado: {e}{Config.COLORES['reset']}")