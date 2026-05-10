from modelo.persona import Persona
from caja_banco import CajaBanco
import time


caja = CajaBanco()

personas_data = [
    {"nombre": "Pedro", "apellido": "Loor", "edad": 30, "telefono": "0991234567", "correo": "pedro.loor@email.com", "direccion": "Quito, Ecuador"},
    {"nombre": "Carmen", "apellido": "Intriago", "edad": 25, "telefono": "0987654321", "correo": "carmen.intriago@email.com", "direccion": "Guayaquil, Ecuador"},
    {"nombre": "Jorge", "apellido": "Menéndez", "edad": 35, "telefono": "0976543210", "correo": "jorge.menendez@email.com", "direccion": "Cuenca, Ecuador"},
    {"nombre": "Valeria", "apellido": "Cedeño", "edad": 28, "telefono": "0965432109", "correo": "valeria.cedeno@email.com", "direccion": "Loja, Ecuador"},
    {"nombre": "Roberto", "apellido": "Anchundia", "edad": 40, "telefono": "0954321098", "correo": "roberto.anchundia@email.com", "direccion": "Ambato, Ecuador"},
]

# Simulación de llegada de personas a la caja del banco
print("\nClientes llegando a la caja de banco...\n")
for data in personas_data:
    persona = Persona(data["nombre"], data["apellido"], data["edad"], data["telefono"], data["correo"], data["direccion"])
    caja.agregar_persona(persona)
    print(f"  >> Turno #{persona.turno} - {persona.nombre} {persona.apellido} toma un turno y espera.")

# Simulación de abandono de fila
print("\n Abandono de fila...\n")
resultado = caja.persona_abandona("Carmen")
if resultado:
    print("  >> Carmen Intriago ha abandonado la fila.")
else:
    print("  >> No se encontró a Carmen en la fila.")
resultado = caja.persona_abandona("David")
if resultado:
    print("  >> David Anchundia ha abandonado la fila.")
else:
    print("  >> No se encontró a David en la fila.")

# Simulación de atención en la caja del banco
print("\nCajero listo. Iniciando atención...\n")
while not caja.esta_vacia():
    persona = caja.atender()
    time.sleep(4)  # Simula el tiempo de atención
    print(f"  [CAJERO] Turno #{persona.turno} - {persona.nombre} {persona.apellido} ha sido atendida.")

print("\nTodos los clientes han sido atendidos.")