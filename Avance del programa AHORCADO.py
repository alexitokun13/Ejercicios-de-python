
import random
import string

"""import random: Trae el módulo de Python para generar valores aleatorios .

import string: Trae constantes de texto predefinidas, como todas las letras mayúsculas (A-Z) y dígitos (0-9).

Python"""
class SalaAhorcado:
    """Representa el núcleo lógico del Servidor para una partida multijugador."""

    def __init__(self, anfitrion: str, intentos_maximos: int = 6):
        # Fase 1: Configuración Inicial
        self.codigo_sala = self._generar_codigo_sala()
        self.jugadores = [anfitrion]
        self.anfitrion = anfitrion
        self.palabra_secreta = ""
        self.letras_adivinadas = set()
        self.intentos_restantes = intentos_maximos
        self.turno_actual_idx = 0
        self.chat = []
        self.partida_activa = False
        self.ganador = None
"""def __init__(...): Método especial que se ejecuta automáticamente al crear una sala nueva. Recibe el nombre del anfitrion y, opcionalmente, los intentos_maximos (por defecto 6). self representa a la sala específica que se está creando.

self.codigo_sala = self._generar_codigo_sala(): Llama al método interno para generar el código único (ej. "A7K2P") y lo guarda.

self.jugadores = [anfitrion]: Crea una lista con los participantes; inicia solo con el anfitrión en la posición 0.

self.anfitrion = anfitrion: Guarda aparte quién creó la sala (útil para declarar ganador si se acaban los intentos).

self.palabra_secreta = "": Empieza vacía hasta que el anfitrión la configure.

self.letras_adivinadas = set(): Crea un conjunto (set) vacío. Se usa set en lugar de una lista porque automáticamente evita letras duplicadas y hace búsquedas mucho más rápidas.

self.intentos_restantes = intentos_maximos: Guarda el contador de vidas (inicia en 6).

self.turno_actual_idx = 0: Índice numérico que señala a quién le toca jugar dentro de la lista self.jugadores (0 = anfitrión, 1 = invitado).

self.chat = []: Lista vacía donde se irá guardando el historial de mensajes.

self.partida_activa = False: Bandera booleana (flag) que controla si el bucle del juego sigue corriendo o no.

self.ganador = None: Empieza en None (vacío) porque al inicio nadie ha ganado aún."""
    def _generar_codigo_sala(self, longitud: int = 5) -> str:
        caracteres = string.ascii_uppercase + string.digits
        return "".join(random.choices(caracteres, k=longitud))
"""El guion bajo inicial (_generar_codigo_sala) es una convención en Python que indica que este método es de uso interno de la clase.

caracteres = ...: Une "ABCDEFGHIJKLMNOPQRSTUVWXYZ" con "0123456789".

random.choices(caracteres, k=longitud): Elige 5 caracteres al azar y devuelve una lista (ej. ['X', '4', 'B', '9', 'Q']).

"".join(...): Pega esa lista en un solo texto sin espacios ("X4B9Q") y lo retorna."""
    def unirse_partida(self, codigo_ingresado: str, invitado: str) -> bool:
        if codigo_ingresado == self.codigo_sala and len(self.jugadores) < 2:
            self.jugadores.append(invitado)
            print(f"[Servidor] {invitado} se unió a la sala {self.codigo_sala}.")
            return True
        print("[Servidor] Error: Código incorrecto o sala llena.")
        return False
"""if codigo_ingresado == self.codigo_sala and len(self.jugadores) < 2:: Valida dos condiciones a la vez: que el código coincida y que haya menos de 2 jugadores en la sala.

self.jugadores.append(invitado): Agrega al Jugador 2 al final de la lista (posición 1).

return True / return False: Devuelve un booleano para que el programa principal sepa si puede continuar o debe detenerse."""
    def configurar_palabra_secreta(self, palabra: str):
        self.palabra_secreta = palabra.strip().upper()
        self.partida_activa = True
        # El invitado (índice 1) o el jugador correspondiente inicia adivinando
        self.turno_actual_idx = 1 if len(self.jugadores) > 1 else 0
        print("[Servidor] Palabra oculta registrada. ¡Inicia la partida!")
"""palabra.strip().upper(): .strip() borra espacios accidentales al inicio o final, y .upper() convierte todo a mayúsculas para que "Python" y "python" se evalúen igual.

self.partida_activa = True: Enciende el juego.

self.turno_actual_idx = 1 if len(self.jugadores) > 1 else 0: Operador ternario; asigna el primer turno al invitado (índice 1) si ya se unió, o al anfitrión (0) si está solo."""