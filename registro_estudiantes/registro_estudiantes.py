# =============================================
# REGISTRO DE ESTUDIANTES - Colecciones en Python
# Lista + Conjunto + Diccionario
# =============================================

# Colecciones principales
estudiantes = {}                    # Diccionario: nombre -> nota
nombres_unicos = set()              # Conjunto: nombres sin repetir
orden_agregados = []                # Lista: orden en que se agregaron los estudiantes

def agregar_estudiante():
    """Agrega un nuevo estudiante usando las tres colecciones."""
    nombre = input("Ingrese el nombre del estudiante: ").strip().title()
    
    if nombre in estudiantes:
        print(f"⚠️  El estudiante '{nombre}' ya está registrado.")
        return
    
    try:
        nota = float(input("Ingrese la nota del estudiante (0-10): "))
        if nota < 0 or nota > 10:
            print("❌ La nota debe estar entre 0 y 10.")
            return
    except ValueError:
        print("❌ Error: Debe ingresar un número para la nota.")
        return
    
    # Guardar en diccionario
    estudiantes[nombre] = nota
    
    # Agregar al conjunto (nombres únicos)
    nombres_unicos.add(nombre)
    
    # Agregar al historial (lista)
    orden_agregados.append(nombre)
    
    print(f"✅ Estudiante '{nombre}' agregado con nota {nota}.")

def mostrar_estudiantes():
    """Muestra todos los estudiantes usando el diccionario."""
    if not estudiantes:
        print("📭 No hay estudiantes registrados aún.")
        return
    
    print("\n📋 Lista de estudiantes:")
    print("-" * 40)
    for nombre, nota in estudiantes.items():
        print(f"Estudiante : {nombre}")
        print(f"Nota       : {nota}")
        print("-" * 40)

def buscar_estudiante():
    """Busca un estudiante en el diccionario."""
    nombre = input("Ingrese el nombre del estudiante a buscar: ").strip().title()
    
    if nombre in estudiantes:
        nota = estudiantes[nombre]
        print(f"\n✅ Estudiante encontrado:")
        print(f"Nombre : {nombre}")
        print(f"Nota   : {nota}")
        # Ejemplo de operación adicional: estado
        estado = "Aprobado" if nota >= 6 else "Reprobado"
        print(f"Estado : {estado}")
    else:
        print(f"❌ No se encontró al estudiante '{nombre}'.")

def eliminar_estudiante():
    """Elimina un estudiante y actualiza las colecciones."""
    nombre = input("Ingrese el nombre del estudiante a eliminar: ").strip().title()
    
    if nombre in estudiantes:
        del estudiantes[nombre]
        nombres_unicos.discard(nombre)   # Eliminar del conjunto si existe
        
        if nombre in orden_agregados:
            orden_agregados.remove(nombre)
        
        print(f"🗑️  Estudiante '{nombre}' eliminado correctamente.")
    else:
        print(f"❌ No se encontró al estudiante '{nombre}'.")

def mostrar_nombres_unicos():
    """Muestra los nombres usando el conjunto."""
    if not nombres_unicos:
        print("No hay nombres registrados.")
        return
    print("\n👥 Nombres únicos de estudiantes:")
    for nombre in sorted(nombres_unicos):
        print(f" - {nombre}")

def mostrar_orden_agregados():
    """Muestra el orden de registro usando la lista."""
    if not orden_agregados:
        print("No hay historial de estudiantes agregados.")
        return
    print("\n📜 Orden en que se agregaron los estudiantes:")
    for i, nombre in enumerate(orden_agregados, 1):
        nota = estudiantes.get(nombre, "N/A")
        print(f"{i}. {nombre} (Nota: {nota})")

def menu():
    """Menú principal."""
    while True:
        print("\n" + "="*45)
        print("     🎓 REGISTRO DE ESTUDIANTES")
        print("="*45)
        print("1. Agregar estudiante")
        print("2. Mostrar todos los estudiantes")
        print("3. Buscar estudiante")
        print("4. Eliminar estudiante")
        print("5. Mostrar nombres únicos (conjunto)")
        print("6. Mostrar orden de agregados (lista)")
        print("7. Salir")
        print("="*45)
        
        opcion = input("Seleccione una opción (1-7): ").strip()
        
        if opcion == "1":
            agregar_estudiante()
        elif opcion == "2":
            mostrar_estudiantes()
        elif opcion == "3":
            buscar_estudiante()
        elif opcion == "4":
            eliminar_estudiante()
        elif opcion == "5":
            mostrar_nombres_unicos()
        elif opcion == "6":
            mostrar_orden_agregados()
        elif opcion == "7":
            print("¡Gracias por usar el Registro de Estudiantes!")
            break
        else:
            print("❌ Opción no válida. Intente de nuevo.")

# ======================
# Ejecución del programa
# ======================
if __name__ == "__main__":
    print("Bienvenido al Sistema de Registro de Estudiantes")
    print("Este programa demuestra el uso de listas, conjuntos y diccionarios.")
    menu()