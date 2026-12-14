# ==============================================================================
# GRUPO 1: IMPORTACIÓN DE LIBRERÍAS
# Trae herramientas integradas de Python para generar valores al azar (random)
# y usar conjuntos de letras y números predefinidos (string).
# ==============================================================================
import random
import string


# ==============================================================================
# GRUPO 2: DEFINICIÓN DE LA CLASE Y ESTADO INICIAL (__init__)
# Crea la plantilla 'SalaAhorcado' que agrupa todos los datos de una partida
# (código, jugadores, palabra secreta, vidas, turnos, chat y ganador).
# ==============================================================================
class SalaAhorcado:
    """Representa el núcleo lógico del Servidor para una partida multijugador."""

    def __init__(self, anfitrion: str, intentos_maximos: int = 6):
        # Inicializa todas las variables de la partida al crearse la sala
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

    # ==========================================================================
    # GRUPO 3: CONFIGURACIÓN DE LA SALA (FASE 1)
    # Genera el código único de 5 caracteres, valida el ingreso del Jugador 2
    # y registra la palabra secreta en mayúsculas para arrancar el juego.
    # ==========================================================================
    def _generar_codigo_sala(self, longitud: int = 5) -> str:
        # Combina letras mayúsculas y dígitos, y elige 5 al azar para el código
        caracteres = string.ascii_uppercase + string.digits
        return "".join(random.choices(caracteres, k=longitud))

    def unirse_partida(self, codigo_ingresado: str, invitado: str) -> bool:
        # Verifica que el código coincida y que haya espacio (máximo 2 jugadores)
        if codigo_ingresado == self.codigo_sala and len(self.jugadores) < 2:
            self.jugadores.append(invitado)
            print(f"[Servidor] {invitado} se unió a la sala {self.codigo_sala}.")
            return True
        print("[Servidor] Error: Código incorrecto o sala llena.")
        return False

    def configurar_palabra_secreta(self, palabra: str):
        # Limpia espacios, convierte a mayúsculas, activa la partida y da el primer turno
        self.palabra_secreta = palabra.strip().upper()
        self.partida_activa = True
        self.turno_actual_idx = 1 if len(self.jugadores) > 1 else 0
        print("[Servidor] Palabra oculta registrada. ¡Inicia la partida!")

    # ==========================================================================
    # GRUPO 4: VISUALIZACIÓN DEL TABLERO, CHAT Y ESTADO (FASE 2)
    # Construye la palabra oculta con guiones bajos, guarda/muestra mensajes
    # del chat e imprime el resumen del turno actual en pantalla.
    # ==========================================================================
    def obtener_tablero(self) -> str:
        # Muestra la letra si ya fue adivinada o un guion bajo '_' si sigue oculta
        return " ".join(
            letra if letra in self.letras_adivinadas else "_"
            for letra in self.palabra_secreta
        )

    def enviar_mensaje_chat(self, jugador: str, mensaje: str):
        # Formatea el mensaje, lo guarda en el historial y lo imprime
        registro = f"[CHAT] {jugador}: {mensaje}"
        self.chat.append(registro)
        print(registro)

    def mostrar_estado_general(self):
        # Imprime el panel informativo con código, turno, tablero, vidas y letras usadas
        print("\n" + "=" * 40)
        print(f"SALA: {self.codigo_sala} | TURNO DE: {self.jugadores[self.turno_actual_idx]}")
        print(f"Palabra:  {self.obtener_tablero()}")
        print(f"Intentos restantes: {self.intentos_restantes}")
        print(f"Letras usadas: {', '.join(sorted(self.letras_adivinadas)) or 'Ninguna'}")
        print("=" * 40)

    # ==========================================================================
    # GRUPO 5: EVALUACIÓN DE INTENTOS, VIDAS Y TURNOS (FASE 3)
    # Procesa lo que escribe el jugador: revisa si es palabra completa o una
    # sola letra, verifica aciertos/fallos, resta intentos y rota el turno.
    # ==========================================================================
    def evaluar_intento(self, intento: str):
        # Normaliza la entrada del jugador e identifica quién está jugando
        intento = intento.strip().upper()
        jugador_actual = self.jugadores[self.turno_actual_idx]

        # Subgrupo A: Si el jugador escribió más de 1 carácter (arriesga palabra completa)
        if len(intento) > 1:
            if intento == self.palabra_secreta:
                self.letras_adivinadas.update(self.palabra_secreta)
                self.ganador = jugador_actual
                print(f"[Servidor] ¡{jugador_actual} acertó la palabra completa!")
            else:
                self._restar_intentos()
                self._cambiar_turno()
                print(f"[Servidor] '{intento}' es incorrecto.")
            return

        # Subgrupo B: Si el jugador escribió 1 sola letra, evita repetir letras ya usadas
        if intento in self.letras_adivinadas:
            print(f"[Servidor] La letra '{intento}' ya fue utilizada.")
            return

        self.letras_adivinadas.add(intento)

        # Subgrupo C: Comprueba si la letra está en la palabra o si fue un fallo
        if intento in self.palabra_secreta:
            print(f"[Servidor] ¡Acierto! La letra '{intento}' está en la palabra.")
            if all(letra in self.letras_adivinadas for letra in self.palabra_secreta):
                self.ganador = jugador_actual
        else:
            print(f"[Servidor] Fallo. La letra '{intento}' no está en la palabra.")
            self._restar_intentos()
            self._cambiar_turno()

    def _restar_intentos(self):
        # Descuenta 1 vida al contador de intentos restantes
        self.intentos_restantes -= 1

    def _cambiar_turno(self):
        # Alterna el índice del turno entre 0 y 1 de forma cíclica
        if len(self.jugadores) > 1:
            self.turno_actual_idx = (self.turno_actual_idx + 1) % len(self.jugadores)

    # ==========================================================================
    # GRUPO 6: CONTROL DE FIN DE PARTIDA Y RESULTADOS (FASE 4)
    # Verifica si ya hay un ganador o si se acabaron los intentos para cerrar
    # la partida, revelar la palabra secreta y anunciar al vencedor.
    # ==========================================================================
    def determinar_fin_partida(self) -> bool:
        # Apaga el juego si existe ganador o si los intentos llegaron a 0
        if self.ganador is not None:
            self.partida_activa = False
            return True
        if self.intentos_restantes <= 0:
            self.partida_activa = False
            return True
        return False

    def mostrar_resultados_finales(self):
        # Muestra el mensaje de cierre, la palabra secreta y quién ganó
        print("\n" + "*" * 40)
        print("FIN DE LA PARTIDA")
        print(f"La palabra secreta era: {self.palabra_secreta}")
        if self.ganador:
            print(f"¡GANADOR: {self.ganador}!")
        else:
            print(f"Sin intentos restantes. Gana el Anfitrión ({self.anfitrion}).")
        print("*" * 40)


# ==============================================================================
# GRUPO 7: BLOQUE PRINCIPAL DE EJECUCIÓN (SIMULACIÓN POR CONSOLA)
# Pide los datos iniciales por teclado, crea la sala y ejecuta el bucle del
# juego turno por turno hasta que la partida termine.
# ==============================================================================
if __name__ == "__main__":
    print("=== JUEGO DEL AHORCADO (AVANCE INICIAL) ===")

    # Subgrupo 7.1: Registro del Anfitrión, Invitado y palabra secreta
    nombre_anfitrion = input("Nombre del Jugador 1 (Anfitrión): ")
    sala = SalaAhorcado(anfitrion=nombre_anfitrion)
    print(f"--> Código de sala generado: {sala.codigo_sala}")

    nombre_invitado = input("\nNombre del Jugador 2 (Invitado): ")
    codigo = input("Ingrese el código de la sala para unirse: ")

    if not sala.unirse_partida(codigo, nombre_invitado):
        exit()

    palabra = input(f"\n[{nombre_anfitrion}] Configure la palabra secreta: ")
    sala.configurar_palabra_secreta(palabra)

    # Subgrupo 7.2: Bucle repetitivo de turnos (corre mientras partida_activa sea True)
    while sala.partida_activa:
        sala.mostrar_estado_general()
        jugador_en_turno = sala.jugadores[sala.turno_actual_idx]

        accion = input(f"[{jugador_en_turno}] Ingrese letra/palabra (o '/chat mensaje'): ")

        # Si el texto empieza con '/chat ', envía el mensaje sin gastar el turno
        if accion.startswith("/chat "):
            sala.enviar_mensaje_chat(jugador_en_turno, accion[6:])
            continue

        # Evalúa el intento y comprueba si la partida ya debe terminar
        sala.evaluar_intento(accion)

        if sala.determinar_fin_partida():
            sala.mostrar_resultados_finales()