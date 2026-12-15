# Renderizar el estilo Roblox (Blender): GitHub Actions ahora, PC con GPU después

## Ahora — gratis en GitHub Actions

Este repo trae `.github/workflows/render-roblox.yml`. Para usarlo:

1. Sube este proyecto a **tu** repo de GitHub (público = minutos gratis en runners estándar).
   Ojo: `.gitignore` ya excluye `node_modules/`, `.venv/`, `videos/*/render/`, `draft.mp4` y
   `final.mp4` — eso está bien, en Actions todo se re-renderiza y sale como artefacto.
2. En GitHub: pestaña **Actions → "Render Roblox (Blender)" → Run workflow**.
   - `topic`: carpeta en `videos/` (prueba primero con `roblox-demo`, no necesita audio).
   - `mode`: `draft` (540×960, para revisar) o `final` (primero hace el draft y luego el 1080×1920).
3. Al terminar: entra a la corrida → sección **Artifacts** → descarga
   `<tema>-<modo>` (zip con `draft.mp4`/`final.mp4`, `report.md` y el storyboard).
   El artefacto se borra a los 30 días.

El workflow instala Blender 4.2.3 con cache, 4 procesos en paralelo
(`ROBLOX_JOBS=4`), transcribe el audio si falta `words.json`, y cachea las
escenas ya renderizadas: si cambias una escena, solo se re-renderiza esa.

Tiempos orientativos (Actions estándar, sin GPU): el draft del ejemplo
de 7 s tarda minutos; un short de 60 s en draft, ~20–40 min; el final varias veces más.

## Después — en casa con la GTX 1050 (más rápido y con vista previa)

Con tu GPU, EEVEE renderiza en minutos y ves el resultado al instante:

1. Instala Blender 4.2 o superior desde blender.org (con su instalador normal).
2. Instala Node 22.18+ y ffmpeg (en Windows: `winget install OpenJS.NodeJS.LTS Gyan.FFmpeg`).
3. En la carpeta del proyecto:
   ```bash
   npm install
   python3 -m venv .venv && .venv/bin/pip install faster-whisper   # en Windows: py -3.12 -m venv .venv (luego .venv\Scripts\pip)
   ```
4. Por video (audio en `videos/<tema>/audio.wav`):
   ```bash
   node core/render.ts videos/<tema> --draft     # borrador 540x960 para revisar por numero de escena
   node core/render.ts videos/<tema> --draft --720   # el mismo borrador a 720x1280 (mas nitido, ~2x mas lento)
   node core/render.ts videos/<tema> --approved  # final 1080x1920, solo tras aprobar el draft
   ```
   Si Blender no se encuentra solo, indica la ruta completa:
   `$env:BLENDER = "C:\Program Files\Blender Foundation\Blender 4.2\blender.exe"` (PowerShell).

Notas:
- La GTX 1050 (4 GB) rinde muy bien en EEVEE para este estilo de bloques;
  si se calienta o falta memoria, baja `ROBLOX_JOBS=2` (o 1).
- El `final.mp4` no va al repo (está en `.gitignore`): súbelo a una Release si quieres guardarlo en GitHub.

## Qué NO hace GitHub Actions aquí

- No hay GPU en el runner estándar: renderiza por CPU (Mesa), pero con
  4 núcleos y ~16 GB va mucho más rápido que la VM de este workspace.
- Los runners con GPU (`larger runners`) son de pago por minuto; no hacen falta.
