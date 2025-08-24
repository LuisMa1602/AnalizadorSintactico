from abc import ABC, abstractmethod

# -------------------------------
# Clase base para elementos de la pila
# -------------------------------
class ElementoPila(ABC):
    @abstractmethod
    def mostrar(self):
        pass

# -------------------------------
# Clases derivadas
# -------------------------------
class Terminal(ElementoPila):
    def __init__(self, simbolo):
        self.simbolo = simbolo

    def mostrar(self):
        return self.simbolo

class NoTerminal(ElementoPila):
    def __init__(self, simbolo):
        self.simbolo = simbolo

    def mostrar(self):
        return self.simbolo

class Estado(ElementoPila):
    def __init__(self, numero):
        self.numero = numero

    def mostrar(self):
        return str(self.numero)

# -------------------------------
# Clase Pila que almacena objetos ElementoPila
# -------------------------------
class Pila:
    def __init__(self):
        self.lista = []

    def push(self, elemento: ElementoPila):
        self.lista.append(elemento)

    def pop(self):
        if self.lista:
            return self.lista.pop()
        return None

    def top(self):
        if self.lista:
            return self.lista[-1]
        return None

    def mostrar(self):
        return " | ".join([e.mostrar() for e in self.lista])

# -------------------------------
# Analizador LR(1) básico
# Gramática: E → id + E | id
# id = 0, + = 1, $ = 2
# NoTerminal E = 3
# Tabla LR como lista de listas
# -------------------------------

tablaLR = [
    [2, 0, 0, 1],   # estado 0
    [0, 3, -1, 0],  # estado 1
    [0, -2, -2, 0], # estado 2
    [2, 0, 0, 4],   # estado 3
    [0, -1, -1, 0]  # estado 4
]

# Reglas: idReglas y lonReglas
idReglas = [3, 3]        # NoTerminal E
lonReglas = [3, 1]       # Regla 1: E->id+E (3 símbolos), Regla 2: E->id (1 símbolo)

# -------------------------------
# Clase Analizador
# -------------------------------
class AnalizadorLR:
    def __init__(self, cadena):
        self.cadena = cadena.split() + ["$"]
        self.indice = 0
        self.pila = Pila()
        self.pila.push(Terminal("$"))
        self.pila.push(Estado(0))

    def simbolo_actual(self):
        return self.cadena[self.indice]

    def tipo_simbolo(self, simbolo):
        if simbolo == "id":
            return 0
        elif simbolo == "+":
            return 1
        elif simbolo == "$":
            return 2
        return -1

    def analizar(self):
        aceptado = False
        while not aceptado:
            estado = int(self.pila.top().mostrar())
            columna = self.tipo_simbolo(self.simbolo_actual())
            accion = tablaLR[estado][columna]

            print(f"Pila: {self.pila.mostrar()}")
            print(f"Entrada: {' '.join(self.cadena[self.indice:])}")
            print(f"Acción: {accion}")
            print("-------------------------")

            if accion > 0:  # Desplazamiento
                self.pila.push(Terminal(self.simbolo_actual()))
                self.pila.push(Estado(accion))
                self.indice += 1
            elif accion < 0:  # Reducción
                regla = abs(accion) - 1
                for _ in range(lonReglas[regla] * 2):  # *2 porque hay símbolos y estados
                    self.pila.pop()
                estado = int(self.pila.top().mostrar())
                self.pila.push(NoTerminal("E"))
                self.pila.push(Estado(tablaLR[estado][idReglas[regla]]))
            elif accion == -1:  # Aceptación
                print("Cadena aceptada.")
                aceptado = True
            else:
                print("Error de sintaxis.")
                break

# -------------------------------
# Ejemplo
# -------------------------------
if __name__ == "__main__":
    analizador = AnalizadorLR("id + id")
    analizador.analizar()