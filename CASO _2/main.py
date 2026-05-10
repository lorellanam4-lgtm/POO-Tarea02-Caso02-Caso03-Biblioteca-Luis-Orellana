from modelo.pila import Pila
from modelo.cola import Cola

print("=" * 50)
print("   TAD PILA — Comportamiento LIFO")
print("=" * 50)

# Ejemplo de uso de Pila
pila = Pila()
pila.push("Steven")
pila.push("Adrian")
pila.push("David")

pila2 = Pila()
pila2.push("Maria")
pila2.push("Camila")
pila.pushAll(pila2)


print(f"Luego pushAll:    {pila}")
print(f"Tope (top):       {pila.top()}")
print(f"Extrae (pop):     {pila.pop()}")
print(f"Pila luego pop:   {pila}")
print(f"Tamaño (size):    {pila.size()}")
print(f"¿Vacía?:          {pila.isEmpty()}")

invertida = pila.reverse()
print(f"Pila invertida:   {invertida}")

# Pruebas de nuevos métodos

print(f"¿Contiene 'Maria'?:   {pila.contiene('Maria')}")
print(f"¿Contiene 'Jose'?:   {pila.contiene('Jose')}")
print(f"¿Contiene 'Steven'?:   {pila.contiene('Steven')}")

copia = pila.copiar()
print(f"Copia de pila:  {copia}")
print(f"Extraemos el ultimo elemento de la copia: {copia.pop()}")
print(f"Extraemos el ultimo elemento de la copia: {copia.pop()}")
print(f"pila original copia {pila}")

print()
print("=" * 50)
print("   TAD COLA — Comportamiento FIFO")
print("=" * 50)

# Ejemplo de uso de Cola
cola = Cola()
cola.push(10)
cola.push(20)
cola.push(30)
cola.push(40)
cola.push(50)


cola2 = Cola()
cola2.push(65)
cola2.push(75)
cola.pushAll(cola2)
print(f"Cola inicial:     {cola}")
print(f"Luego pushAll:    {cola}")
print(f"Frente (top):     {cola.top()}")
print(f"Extrae (pop):     {cola.pop()}")
print(f"Cola luego pop:   {cola}")
print(f"Tamaño (size):    {cola.size()}")
print(f"¿Vacía?:          {cola.isEmpty()}")

invertida_cola = cola.reverse()
print(f"Cola invertida:   {invertida_cola}")

# Pruebas de nuevos métodos
print(f"¿Contiene '50'?:   {cola.contiene(50)}")
print(f"¿Contiene '999'?:   {cola.contiene(999)}")
print(f"¿Contiene '20'?:   {cola.contiene(20)}")
print(f"¿Contiene '88'?:   {cola.contiene(88)}")
copia_cola = cola.copiar()
print(f"Copia de cola:    {copia_cola}")
print(f"Extraemos el ultimo elemento de la copia: {copia_cola.pop()}")
print(f"Extraemos el ultimo elemento de la copia: {copia_cola.pop()}")
print(f"Copia después de pop: {copia_cola}")
print(f"Elementos de la cola original{cola}")
