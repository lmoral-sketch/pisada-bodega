"""
Corre el trabajo completo, en orden, desde cero.

    python ejecutar_todo.py

Reproduce los cuatro experimentos, regenera los gráficos y vuelve a construir
la presentación con las cifras recién obtenidas. Es el camino que debería
seguir cualquiera que clone el repositorio para verificar los resultados.

Las simulaciones usan semillas fijas, así que los números son idénticos en
cualquier máquina. Demora unos 15 minutos.
"""

import subprocess
import sys
import os
import time

AQUI = os.path.dirname(os.path.abspath(__file__))

PASOS = [
    ("experimentos/e01_base.py", "Modelo base: el día típico"),
    ("experimentos/e02_carga.py", "Pruebas de carga: los límites"),
    ("experimentos/e03_mejoras.py", "Mejoras propuestas y comparadas"),
    ("experimentos/e04_limite_mejorado.py", "El límite, después de la mejora"),
    ("experimentos/g00_graficos.py", "Gráficos de la presentación"),
    ("experimentos/g01_presentacion.py", "Presentación"),
]


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    print("Bodega Pisada — ejecución completa")
    print("=" * 60)
    inicio = time.time()
    for ruta, descripcion in PASOS:
        print(f"\n▶ {descripcion}")
        print(f"  {ruta}")
        t = time.time()
        r = subprocess.run([sys.executable, os.path.join(AQUI, ruta)],
                           cwd=AQUI, capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
        if r.returncode != 0:
            print(f"  ✗ FALLÓ (código {r.returncode})")
            print((r.stderr or "")[-1500:])
            sys.exit(r.returncode)
        print(f"  ✓ {time.time() - t:.0f} s")
    print(f"\nListo en {(time.time() - inicio) / 60:.1f} minutos.")
    print("Resultados en resultados/ · presentación en docs/presentacion.html")


if __name__ == "__main__":
    main()
