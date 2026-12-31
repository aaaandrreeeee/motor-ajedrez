from itertools import product

class Ajedrez:

    def __init__(self, tablero=None):
        self.tablero = [
    ['r', 'n', 'b', 'q', 'k', 'b', 'n', 'r'],
    ['p', 'p', 'p', 'p', 'p', 'p', 'p', 'p'],
    ['.', '.', '.', '.', '.', '.', '.', '.'],
    ['.', '.', '.', '.', '.', '.', '.', '.'],
    ['.', '.', '.', '.', '.', '.', '.', '.'],
    ['.', '.', '.', '.', '.', '.', '.', '.'],
    ['P', 'P', 'P', 'P', 'P', 'P', 'P', 'P'],
    ['R', 'N', 'B', 'Q', 'K', 'B', 'N', 'R']]
        self.contador_jugadas = 1 # * Esto es para el "w" o "b" del FEN
        self.medios_turnos = 0 # * Esto es para el contador de medios turnos sin capturas -> tablas por falta de capturas
                                # * tras 50 medios turnos sin capturar
        self.enroque_corto_w = True
        self.enroque_largo_w = True
        self.enroque_corto_b = True
        self.enroque_largo_b = True # ! Cambiar a False en caso de movimiento de rey, torre, capturas de torre o obstáculo
        self.en_passant = "-"

    def leer_fen(self, cadena_fen):

        lista_fen = [[]]
        indice = 0

        for caracter in cadena_fen:
            if caracter != "/" and not caracter.isdigit():
                lista_fen[indice].append(caracter)
            elif caracter.isdigit():
                for i in range(int(caracter)):
                    lista_fen[indice].append(".")
            else:
                lista_fen.append([])
                indice += 1
        return lista_fen


    def leer_tablero(self):
        lista = []
        for fila in self.tablero:
            string = ""
            contador_vacios = 0

            for columna in fila:
                if columna != ".":
                    if contador_vacios == 0:
                        string = string + columna
                    else:
                        string = string + str(contador_vacios) + columna
                        contador_vacios = 0
                else:
                    contador_vacios += 1

            if contador_vacios > 0:
                string = string + str(contador_vacios)
            lista.append(string)

        cadena_fen = "/".join(lista)
        return cadena_fen

    def turnos(self):
        return "w" if self.contador_jugadas % 2 == 1 else "b"

    def armar_etiqueta_enroque(self):
        string_enroque = ""
        comb = [self.enroque_corto_w, self.enroque_largo_w, self.enroque_corto_b, self.enroque_largo_b]
        if comb[0] == True:
            string_enroque += "K"
        if comb[1] == True:
            string_enroque += "Q"
        if comb[2] == True:
            string_enroque += "k"
        if comb[3] == True:
            string_enroque += "q"
        if string_enroque == "":
            string_enroque = "-"
        return string_enroque

    def armar_fen(self):
        return self.leer_tablero() + " " + self.turnos() + " " + self.armar_etiqueta_enroque() + " " + self.en_passant + " " + str(self.medios_turnos) + " " + str(self.contador_jugadas)