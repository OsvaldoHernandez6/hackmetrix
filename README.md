# Radar · Hackmetrix

Benchmark de Hackmetrix frente a Delta Protect, Calut y Strike. Corte: 28 de diciembre de 2026.

## Publicar
1. Sube el **contenido** de esta carpeta a un repo privado de GitHub (incluye `.gitignore` y `.vercelignore`).
2. En Vercel: New Project → importa el repo → Framework "Other" → Deploy.
3. En local: `python3 -m http.server` y abre http://localhost:8000 (con doble clic no carga `data.json`).

`.vercelignore` evita publicar `src/`, que solo contiene el código para regenerar el sitio. Las notas de investigación (`src/raw/`) no se suben al repo.

## Módulos
RES Resumen · CAT Panorama · LI LinkedIn · IG Instagram · ADS Anuncios · TRU Confianza · OPP Oportunidades · DX Diagnóstico · SRC Fuentes

## Actualizar
Edita `src/build_data.py` (cifras, textos, puntaje) y corre `python3 src/build.py`. Los logos están en `src/logos/`.
