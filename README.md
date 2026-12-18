# Portafolio · Kevin Begambre

Sitio estático bilingüe, sin dependencias ni JavaScript. Pesa ~27 MB, casi todo por los 3 reels.

## Estructura

```
index.html                  Inicio (ES)
proyectos/*.html            Casos de estudio (ES): fudflow, printity, master, tsa
en/index.html               Home (EN)
en/projects/*.html          Case studies (EN)
assets/css/site.css         Estilos (un tema por proyecto)
assets/img/                 Foto y mascota Apolo
media/                      Reels comprimidos (mp4 720p) y portadas (jpg)
cv/                         Hojas de vida en PDF (ES y EN)
build/                      Generador: content.py (textos), diagrams.py (SVG), build.py
```

## Editar y regenerar

1. Cambia los textos en `build/content.py` (ES y EN) o los diagramas en `build/diagrams.py`.
2. Ejecuta: `python build/build.py`
3. Para verlo en local: `python -m http.server 8765` y abre http://localhost:8765

No edites los `.html` a mano: el generador los sobrescribe.

## Publicar en GitHub Pages (gratis)

1. Crea un repositorio público, por ejemplo `kebrett.github.io` (queda en https://kebrett.github.io).
2. Sube el contenido de esta carpeta (la carpeta `build/` es opcional).
3. En el repositorio: Settings → Pages → Source: "Deploy from a branch", rama `main`, carpeta `/ (root)`.
4. A los pocos minutos queda publicado.

### Dominio propio (opcional)

1. Compra el dominio (por ejemplo `kevinbegambre.com`).
2. En Settings → Pages → Custom domain escribe el dominio; GitHub crea el archivo `CNAME`.
3. En el proveedor del dominio crea los registros DNS que indica GitHub (A hacia las IP de GitHub Pages o CNAME hacia `kebrett.github.io`).
4. Activa "Enforce HTTPS".

Alternativas igual de simples: Cloudflare Pages o Netlify (arrastrar la carpeta).

## Después de publicar

- Agregar la URL en LinkedIn como sitio web de tipo "Portfolio".
- Agregar la URL en las hojas de vida (cv/build/cv_content.py) y regenerarlas.
- Probar los videos en un celular (cargan solo al darle play).
