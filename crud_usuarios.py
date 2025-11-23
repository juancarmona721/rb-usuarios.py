from persistencia import (
    cargar_datos, guardar_datos, 
    ARCHIVO_USUARIOS, CAMPOS_USUARIOS
)

# --- Funciones Auxiliares ---
def _obtener_siguiente_id(usuarios):
    """Calcula el ID más alto y devuelve el siguiente número."""
    if not usuarios:
        return 1
    max_id = max(int(u['id']) for u in usuarios)
    return max_id + 1

def _buscar_usuario(usuarios, correo):
    """Busca un usuario por correo y devuelve el índice y el usuario."""
    for i, u in enumerate(usuarios):
        if u['correo'].lower() == correo.lower():
            return i, u
    return -1, None

# --- Funciones CRUD ---

def crear_usuario():
    """Permite ingresar y guardar un nuevo usuario."""
    usuarios = cargar_datos(ARCHIVO_USUARIOS)
    print("\n--- CREAR NUEVO USUARIO ---")
    
    # 1. Recolección de datos
    nombre = input("Nombre: ").strip()
    apellido = input("Apellido: ").strip()
    correo = input("Correo (será el ID de búsqueda): ").strip()

    # 2. Validación de unicidad del correo
    if _buscar_usuario(usuarios, correo)[0] != -1:
        print(f"Error: El correo '{correo}' ya está registrado.")
        return

    # 3. Creación y guardado
    nuevo_usuario = {
        'id': _obtener_siguiente_id(usuarios),
        'nombre': nombre,
        'apellido': apellido,
        'correo': correo
    }
    
    usuarios.append(nuevo_usuario)
    if guardar_datos(usuarios, ARCHIVO_USUARIOS, CAMPOS_USUARIOS):
        print(f" Usuario '{nombre} {apellido}' creado con éxito.")

def listar_usuarios():
    """Muestra todos los usuarios registrados."""
    usuarios = cargar_datos(ARCHIVO_USUARIOS)
    
    print("\n--- LISTA DE USUARIOS ---")
    if not usuarios:
        print("El sistema no tiene usuarios registrados.")
        return
        
    for u in usuarios:
        print(f"ID: {u['id']} | Nombre: {u['nombre']} {u['apellido']} | Correo: {u['correo']}")
    print("-" * 40)

def buscar_usuario():
    """Busca y muestra la información de un usuario específico por correo."""
    usuarios = cargar_datos(ARCHIVO_USUARIOS)
    print("\n--- BUSCAR USUARIO ---")
    correo_busqueda = input("Ingrese el correo del usuario a buscar: ").strip()
    
    indice, usuario_encontrado = _buscar_usuario(usuarios, correo_busqueda)
    
    if usuario_encontrado:
        print("\n--- DATOS DEL USUARIO ---")
        print(f"ID: {usuario_encontrado['id']}")
        print(f"Nombre: {usuario_encontrado['nombre']} {usuario_encontrado['apellido']}")
        print(f"Correo: {usuario_encontrado['correo']}")
    else:
        print(f" Usuario con correo '{correo_busqueda}' no encontrado.")

def actualizar_usuario():
    """Busca un usuario por correo y permite modificar sus datos."""
    usuarios = cargar_datos(ARCHIVO_USUARIOS)
    print("\n--- ACTUALIZAR USUARIO ---")
    correo_actualizar = input("Ingrese el correo del usuario a actualizar: ").strip()
    
    indice, usuario_a_actualizar = _buscar_usuario(usuarios, correo_actualizar)

    if indice != -1:
        print(f"Usuario encontrado: {usuario_a_actualizar['nombre']} {usuario_a_actualizar['apellido']}")
        
        nuevo_nombre = input(f"Nuevo Nombre (actual: {usuario_a_actualizar['nombre']}): ").strip() or usuario_a_actualizar['nombre']
        nuevo_apellido = input(f"Nuevo Apellido (actual: {usuario_a_actualizar['apellido']}): ").strip() or usuario_a_actualizar['apellido']
        
        usuarios[indice]['nombre'] = nuevo_nombre
        usuarios[indice]['apellido'] = nuevo_apellido
        
        if guardar_datos(usuarios, ARCHIVO_USUARIOS, CAMPOS_USUARIOS):
            print(f" Usuario con correo {correo_actualizar} actualizado con éxito.")
    else:
        print(f" Usuario con correo '{correo_actualizar}' no encontrado.")

def eliminar_usuario():
    """Busca un usuario por correo y lo elimina del sistema."""
    usuarios = cargar_datos(ARCHIVO_USUARIOS)
    print("\n--- ELIMINAR USUARIO ---")
    correo_eliminar = input("Ingrese el correo del usuario a ELIMINAR: ").strip()
    
    indice, usuario_a_eliminar = _buscar_usuario(usuarios, correo_eliminar)

    if indice != -1:
        confirmacion = input(f"¿Está seguro que desea eliminar a {usuario_a_eliminar['nombre']}? (s/n): ").lower().strip()
        
        if confirmacion == 's':
            usuarios.pop(indice) 
            if guardar_datos(usuarios, ARCHIVO_USUARIOS, CAMPOS_USUARIOS):
                print(f" Usuario con correo {correo_eliminar} ELIMINADO con éxito.")
        else:
            print(" Eliminación cancelada.")
    else:
        print(f" Usuario con correo '{correo_eliminar}' no encontrado.")