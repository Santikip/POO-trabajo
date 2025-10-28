# TP Integrador — POO (Biblioteca)


## Descripción


Este proyecto implementa un sistema sencillo de gestión de una biblioteca mediante programación orientada a objetos en Python.


Clases principales:
- `Book`: representa un libro (id, título, autor, copias).
- `Library`: maneja el catálogo, préstamos y devoluciones. El catálogo está encapsulado en `__catalog`.


Características implementadas según la consigna:
- 1 clase principal (`Library`) junto a una clase secundaria (`Book`).
- `Library` tiene más de 3 atributos (incluye una colección `__catalog` y la lista `loans`).
- Más de 3 métodos: `add_book`, `loan_book`, `return_book`, `find_book`, `list_available`, `show_loans`.
- Encapsulamiento: atributo crítico `__catalog` con doble guión bajo.
- Constructor `__init__` y uso correcto de `self` en ambas clases.
- Menú simple en consola con 7 opciones (0–6).
- Validaciones básicas: no permitir strings vacíos, no permitir copias negativas, validar cantidades como enteros.
- Salidas claras por `print` explicando cada acción.


## Cómo ejecutar


1. Asegúrate de tener Python 3.8+ instalado.
2. Clona el repositorio o descarga `tp_integrador_poo.py`.
3. En la terminal, ejecuta:


```bash
python3 tp_integrador_poo.py