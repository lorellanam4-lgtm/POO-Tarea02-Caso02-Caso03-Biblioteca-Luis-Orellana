class Persona:

    _contador_turno = 0

    def __init__(self, nombre, apellido, edad, telefono, correo, direccion):
        Persona._contador_turno += 1
        self._turno = Persona._contador_turno
        self._nombre = nombre
        self._apellido = apellido
        self._edad = edad
        self._telefono = telefono
        self._correo = correo
        self._direccion = direccion

    @property
    def turno(self):
        return self._turno

    @property
    def nombre(self):
        return self._nombre

    @property
    def apellido(self):
        return self._apellido

    @property
    def edad(self):
        return self._edad

    @property
    def telefono(self):
        return self._telefono

    @property
    def correo(self):
        return self._correo

    @property
    def direccion(self):
        return self._direccion

    def __str__(self):
        return f"{self._nombre} {self._apellido}"
