from modelo.cola import Cola

class CajaBanco:

    def __init__(self):
        self._cola = Cola()

    def agregar_persona(self, persona):
        self._cola.push(persona)

    def atender(self):
        return self._cola.pop()

    def esta_vacia(self):
        return self._cola.isEmpty()

    def persona_abandona(self, nombre):
        """Elimina la primera persona con el nombre dado y devuelve True si se encontró."""
        cola_temporal = Cola()
        encontrado = False

        while not self._cola.isEmpty():
            persona = self._cola.pop()
            if not encontrado and persona.nombre == nombre:
                encontrado = True
                continue
            cola_temporal.push(persona)

        while not cola_temporal.isEmpty():
            self._cola.push(cola_temporal.pop())

        return encontrado