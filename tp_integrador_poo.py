"""
TP Integrador — POO aplicada a una realidad cotidiana
Realidad elegida: Biblioteca (gestión de libros y préstamos)
Archivo: tp_integrador_poo.py
"""

from datetime import datetime

class Book:
    """Clase que representa un libro."""
    def __init__(self, book_id: str, title: str, author: str, copies: int = 1):
        if not book_id.strip():
            raise ValueError("ID de libro no puede estar vacío.")
        if not title.strip():
            raise ValueError("El título no puede estar vacío.")
        if not author.strip():
            raise ValueError("El autor no puede estar vacío.")
        if copies < 0:
            raise ValueError("La cantidad de ejemplares no puede ser negativa.")

        self.book_id = book_id
        self.title = title
        self.author = author
        self.copies = copies

    def __str__(self):
        return f"[{self.book_id}] '{self.title}' por {self.author} (copias: {self.copies})"


class Library:
    """
    Clase principal: Biblioteca

    Atributos:
    - name: nombre de la biblioteca
    - address: dirección (string)
    - __catalog: diccionario encapsulado {book_id: Book}
    - loans: lista de tuplas (book_id, borrower, date)
    """

    def __init__(self, name: str, address: str):
        if not name.strip():
            raise ValueError("El nombre de la biblioteca no puede estar vacío.")
        if not address.strip():
            raise ValueError("La dirección no puede estar vacía.")

        self.name = name
        self.address = address
        self.__catalog = {}  # Encapsulado: catálogo privado
        self.loans = []      # Lista de préstamos realizados

    # --- Métodos que modifican estado ---
    def add_book(self, book: Book):
        """Agrega un libro al catálogo (si ya existe, suma copias)."""
        if not isinstance(book, Book):
            raise TypeError("Se debe pasar una instancia de Book.")

        if book.book_id in self.__catalog:
            existing = self.__catalog[book.book_id]
            existing.copies += book.copies
            print(f"Se sumaron {book.copies} copias a '{existing.title}'. Total: {existing.copies}.")
        else:
            self.__catalog[book.book_id] = book
            print(f"Libro agregado: {book}")

    def loan_book(self, book_id: str, borrower: str):
        """Presta un libro: reduce copias y registra el préstamo."""
        if not book_id.strip():
            print("ID de libro vacío. Operación cancelada.")
            return
        if not borrower.strip():
            print("Nombre del prestatario vacío. Operación cancelada.")
            return

        book = self.__catalog.get(book_id)
        if not book:
            print(f"No existe libro con ID '{book_id}'.")
            return
        if book.copies <= 0:
            print(f"No hay copias disponibles de '{book.title}'.")
            return

        book.copies -= 1
        loan_record = (book_id, borrower, datetime.now())
        self.loans.append(loan_record)
        print(f"Préstamo realizado: '{book.title}' a {borrower} — fecha: {loan_record[2].strftime('%Y-%m-%d %H:%M:%S')}")

    def return_book(self, book_id: str, borrower: str):
        """Devuelve un libro: aumenta copias y remueve el registro de préstamo más reciente del prestatario si existe."""
        if not book_id.strip() or not borrower.strip():
            print("ID o nombre vacío. Operación cancelada.")
            return

        book = self.__catalog.get(book_id)
        if not book:
            print(f"No existe libro con ID '{book_id}' en el catálogo.")
            return

        # Buscar préstamo existente (busca el más reciente del mismo borrower y book_id)
        for i in range(len(self.loans)-1, -1, -1):
            bid, bname, date = self.loans[i]
            if bid == book_id and bname.lower() == borrower.lower():
                # remover ese préstamo
                self.loans.pop(i)
                book.copies += 1
                print(f"Devolución registrada: '{book.title}' por {borrower} — fecha devolución: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
                return

        print(f"No se encontró un préstamo activo de '{book.title}' a {borrower}.")

    # --- Métodos que consultan estado (no modifican) ---
    def find_book(self, query: str):
        """Busca libros por ID, título o autor (no modifica estado)."""
        q = query.strip().lower()
        if not q:
            print("Consulta vacía.")
            return []

        results = []
        for book in self.__catalog.values():
            if q in book.book_id.lower() or q in book.title.lower() or q in book.author.lower():
                results.append(book)
        return results

    def list_available(self):
        """Lista todos los libros del catálogo con sus copias (no modifica estado)."""
        if not self.__catalog:
            print("El catálogo está vacío.")
            return []
        return list(self.__catalog.values())

    def show_loans(self):
        """Muestra préstamos activos."""
        if not self.loans:
            print("No hay préstamos activos.")
            return
        print("Préstamos activos:")
        for bid, borrower, date in self.loans:
            book = self.__catalog.get(bid)
            title = book.title if book else '(libro borrado)'
            print(f" - {title} [{bid}] prestado a {borrower} el {date.strftime('%Y-%m-%d %H:%M:%S')}")


# --- Interfaz de consola (menú) ---

def main_menu(library: Library):
    MENU = """
    ====== MENÚ BIBLIOTECA ======
    1) Agregar libro
    2) Prestar libro
    3) Devolver libro
    4) Buscar libros
    5) Listar catálogo
    6) Ver préstamos activos
    0) Salir
    """

    while True:
        print(MENU)
        choice = input("Elija una opción: ").strip()
        if choice == '1':
            try:
                bid = input("ID del libro: ").strip()
                title = input("Título: ").strip()
                author = input("Autor: ").strip()
                copies_str = input("Cantidad de copias (número entero): ").strip()
                if not copies_str.isdigit():
                    print("Cantidad inválida — debe ser un entero no negativo.")
                    continue
                copies = int(copies_str)
                book = Book(bid, title, author, copies)
                library.add_book(book)
            except Exception as e:
                print(f"Error al agregar libro: {e}")

        elif choice == '2':
            bid = input("ID del libro a prestar: ").strip()
            borrower = input("Nombre del prestatario: ").strip()
            library.loan_book(bid, borrower)

        elif choice == '3':
            bid = input("ID del libro a devolver: ").strip()
            borrower = input("Nombre del que devuelve: ").strip()
            library.return_book(bid, borrower)

        elif choice == '4':
            q = input("Buscar por ID/título/autor: ").strip()
            results = library.find_book(q)
            if not results:
                print("No se encontraron resultados.")
            else:
                print(f"Se encontraron {len(results)} resultado(s):")
                for b in results:
                    print(f" - {b}")

        elif choice == '5':
            items = library.list_available()
            if items:
                print(f"Catálogo de la biblioteca '{library.name}':")
                for b in items:
                    print(f" - {b}")

        elif choice == '6':
            library.show_loans()

        elif choice == '0':
            print("Saliendo. ¡Hasta luego!")
            break

        else:
            print("Opción inválida. Por favor ingrese un número de las opciones.")


if __name__ == '__main__':
    # Crear una biblioteca de ejemplo y precargar algunos libros de muestra
    lib = Library("Biblioteca Central", "Av. Principal 123")
    lib.add_book(Book("B001", "Cien años de soledad", "Gabriel García Márquez", 3))
    lib.add_book(Book("B002", "El Principito", "Antoine de Saint-Exupéry", 2))
    lib.add_book(Book("B003", "1984", "George Orwell", 1))

    # Iniciar menú interactivo
    main_menu(lib)