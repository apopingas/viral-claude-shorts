# Subir este proyecto a TU GitHub (2 minutos, una sola vez)

El repo queda publico para que los minutos de GitHub Actions salgan gratis.
Las carpetas pesadas (node_modules, .venv, renders) NO se suben: ya estan
en .gitignore. GitHub reinstala todo en cada corrida.

## Opcion A — desde la web (sin instalar nada)

1. Entra a github.com -> boton "+" (arriba a la derecha) -> "New repository".
2. Nombre: `viral-claude-shorts`  ·  Publico  ·  NO marques "Add a README"
   ni "Add .gitignore" (este proyecto ya trae los suyos).
3. Click "Create repository". Te da un comando parecido a:
     git remote add origin https://github.com/TU_USUARIO/viral-claude-shorts.git
     git branch -M main
     git push -u origin main
   (Esto ya esta hecho en la carpeta: solo falta pegar esas 3 lineas
   en una terminal abierta AQUI dentro de viral-claude-shorts, en tu PC.
   Requiere tener Git instalado.)

## Opcion B — arrastrar los archivos en la web (lento: ~112 archivos)

En la pagina del repo nuevo: "uploading an existing file" y arrastrar
el contenido de la carpeta. Funciona, pero tardas mas.

## Al terminar (tengas Git o no)

1. En tu repo: pestania **Actions**. Si no aparece "Render Roblox (Blender)",
   espera 1 minuto y recarga (GitHub lo detecta al subir el workflow).
2. **Run workflow** -> topic: `roblox-demo` -> mode: `draft` -> Run.
3. Al acabar (minutos), baja el artefacto `<tema>-draft` desde la corrida.

## Despues, en casa con la GTX 1050

Solo ejecutas en tu PC: `node core/render.ts videos/<tema> --draft`
y luego `--approved`. La guia completa esta en RENDER.md.
