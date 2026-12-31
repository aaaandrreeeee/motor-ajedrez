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
        self.contador_jugadas = 0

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
        return lista_fen #Invierto el tablero para tener el orden natural de este


    def leer_tablero(self, tablero):
        lista = []
        for fila in tablero:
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