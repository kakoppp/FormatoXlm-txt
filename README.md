# Logs de facturas

Genera una línea de log por cada XML de CA4XML:

    OK|RUT emisor|TipoDTE|Folio|FchEmis|RUTRecep|custodium-uri|

## frontend/ (la página web)
- `index.html`: la página lista. **Es el único archivo que hay que subir** (GitHub Pages, Netlify, etc.).
  Lee .zip, .rar o archivos .xml sueltos en el navegador y entrega todas las líneas juntas, y además un .txt por documento
  (descarga uno a uno o todos en un .zip).
- `fuente/`: las piezas para rearmarla. Si cambias `plantilla.html`, ejecuta:

      node frontend/fuente/armar.js

## backend/ (script para el PC)
- `generar_logs.py`: lee los XML de una carpeta y escribe un `TipoDTE_Folio.txt` por documento.

      python backend/generar_logs.py              # lee ./datos y escribe en ./salida
      python backend/generar_logs.py carpeta -o destino

No subas las carpetas `datos/` ni `salida/`: tienen datos reales de clientes.
