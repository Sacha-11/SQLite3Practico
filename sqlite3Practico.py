import sqlite3

conexion = sqlite3.connect("feria.db")
cursor = conexion.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS intentos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    jugador TEXT NOT NULL,
    puntos INTEGER
)
""")
conexion.commit()

opcion = ""

while opcion != "4":
    print("\n--- Menu ---")
    print("1. Registrar un intento")
    print("2. Ver todos los intentos")
    print("3. Ver el total de intentos")
    print("4. Salir")
    opcion = input("Elegi una opcion (1-4): ")

    if opcion == "1":
        nombre = input("Ingrese el nombre de jugador: ")
        puntaje = int(input("Ingrese el resultado (0 a 10): "))

        if 0 <= puntaje <= 10:
            cursor.execute("INSERT INTO intentos (jugador, puntos) VALUES (?, ?)", (nombre, puntaje))
            conexion.commit()

            if puntaje >= 6:
                print("Desafio superado")
            else:
                print("Segui practicando :D")
        else:
            print("Error: El valor insertado no es correcto ingrese un valor del 0 al 10. Gracias")

    elif opcion == "2":
        cursor.execute("SELECT id, jugador, puntos FROM intentos")
        filas = cursor.fetchall()

        if not filas:
            print("No hay intentos encontrados.")
        else:
            print("\nLista de intentos:")
            for fila in filas:
                print(f"ID: {fila[0]} | Jugador: {fila[1]} | Puntos: {fila[2]}")

    elif opcion == "3":
        cursor.execute("SELECT COUNT(*) FROM intentos")
        total = cursor.fetchone()[0]
        print(f"Total de intentos: {total}")

    elif opcion == "4":
        print("Saliendo del programa... Bye bye :(")

    else:
        print("Opcion incorrecta ")

conexion.close()