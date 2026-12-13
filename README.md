# Pilas y Colas en Python

Aplicación de consola interactiva en Python que demuestra el funcionamiento de las estructuras de datos **Pila** (LIFO) y **Cola** (FIFO) sobre una lista de Python.

## Archivos

- `listas y colas.py`: programa con menú interactivo (`menu_1` y `menu_2`) que permite elegir entre modo **Pila** (`metodo_pila`) o **Cola** (`metodo_cola`) y realizar las siguientes operaciones:
  1. Ver el número de elementos y el contenido.
  2. Añadir un elemento (`append`).
  3. Ver y retirar el elemento (`pop()` en pila, `pop(0)` en cola).
  4. Consultar el siguiente elemento sin retirarlo (`lista[-1]` en pila, `lista[0]` en cola).
  5. Verificar si está vacía.
  6. Vaciar todos los elementos (`clear`).

## Requisitos

- Python 3.
- Usa `os.system('clear')`, pensado para terminales Unix/Linux.

## Cómo ejecutar

```bash
python3 "listas y colas.py"
```
