"""Genera el informe STARK del multiverso como archivo de texto."""

from datetime import datetime, timezone

from multiverso import universos

ARCHIVO = "informe_multiverso.txt"


def generar_informe(ruta=ARCHIVO):
    total = 0
    with open(ruta, "w", encoding="utf-8") as informe:
        informe.write("INFORME STARK-CI\n")
        informe.write("=" * 40 + "\n")
        informe.write(f"Fecha UTC: {datetime.now(timezone.utc):%Y-%m-%d %H:%M:%S}\n\n")
        for nombre, heroes in universos.items():
            informe.write(f"Universo: {nombre}\n")
            for heroe in heroes:
                informe.write(f" - {heroe}\n")
            informe.write(f"Total: {len(heroes)}\n\n")
            total += len(heroes)
        informe.write("=" * 40 + "\n")
        informe.write(f"TOTAL DE HEROES: {total}\n")


if __name__ == "__main__":
    generar_informe()
    print("Informe generado correctamente.")
