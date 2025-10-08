
class Pila:
    def __init__(self):
        self.items = []

    def apilar(self, elemento):
        self.items.append(elemento)

    def desapilar(self):
        if not self.esta_vacia():
            return self.items.pop()
        else:
            return None

    def esta_vacia(self):
        return len(self.items) == 0


pila = Pila()


pila.apilar("A")
pila.apilar("B")
pila.apilar("C")

print("Pila actual:", pila.items)


pila.desapilar()

print("Después de desapilar:", pila.items)
