"""Sistema STARK de control del multiverso."""

universos = {
    "Tierra-616": ["Iron Man", "Thor", "Hulk"],
    "Tierra-838": ["Doctor Strange", "Capitana Marvel"],
    "Tierra-199999": ["Spider-Man", "Ant-Man"],
    "Tierra-120703": ["Spider-Man", "Gwen Stacy"],
    "Tierra-Mística": ["Doctor Strange", "Wong", "Bruja Escarlata"],
    "Tierra-Arácnida": ["Miles Morales", "Spider-Gwen"],
    "Tierra-Asgard": ["Thor", "Loki", "Valkyrie"],
}


def obtener_heroes(universo):
    """Devuelve la lista de héroes de un universo (vacía si no existe)."""
    return universos.get(universo, [])


def contar_heroes(universo):
    """Cuenta los héroes de un universo."""
    return len(obtener_heroes(universo))


def agregar_heroe(universo, heroe):
    """Añade un héroe a un universo, creándolo si no existe y evitando duplicados."""
    if universo not in universos:
        universos[universo] = []
    if heroe not in universos[universo]:
        universos[universo].append(heroe)
    return universos[universo]


def existe_heroe(universo, heroe):
    """Indica si un héroe pertenece a un universo."""
    return heroe in obtener_heroes(universo)


def transferir_heroe(origen, destino, heroe):
    """Mueve un héroe de un universo a otro.

    Devuelve True si la transferencia se ha hecho y False si el héroe no está
    en el universo de origen o si origen y destino son el mismo universo.
    El universo de destino se crea si no existe y no se duplican héroes.
    """
    if origen == destino or not existe_heroe(origen, heroe):
        return False
    universos[origen].remove(heroe)
    agregar_heroe(destino, heroe)
    return True


if __name__ == "__main__":
    print("=== SISTEMA STARK MULTIVERSO ===")
    for nombre in universos:
        print(f"{nombre}: {contar_heroes(nombre)} héroes")
