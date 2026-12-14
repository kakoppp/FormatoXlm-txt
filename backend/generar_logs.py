"""
Genera los logs TipoDTE_Folio.txt a partir de los XML de CA4XML (Acepta).

Formato de cada log (una linea, terminada en | y un CR (\\r), igual que el ejemplo):
    OK|RUT_EMISOR|TipoDTE|Folio|FchEmis|RUTRecep|custodium-uri|

Uso:
    python generar_logs.py                      -> procesa todos los .xml de ..\\datos
    python generar_logs.py carpeta_o_archivo... -> procesa esas carpetas / archivos
    python generar_logs.py ... -o carpeta_salida

Por defecto los .txt quedan en una carpeta "salida" junto a la carpeta de los XML.
"""
import argparse
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

RUT_EMISOR = "96718630-9"
CAMPOS_DTE = ["TipoDTE", "Folio", "FchEmis", "RUTRecep"]


def nombre_local(tag):
    return tag.rsplit("}", 1)[-1]


def extraer(xml_path):
    """Devuelve dict con los campos del DTE y la URL de custodium."""
    root = ET.parse(xml_path).getroot()
    datos = {}
    for el in root.iter():
        nombre = nombre_local(el.tag)
        if nombre in CAMPOS_DTE and nombre not in datos:
            datos[nombre] = (el.text or "").strip()
        elif nombre == "item" and el.get("name") == "custodium-uri" and "url" not in datos:
            datos["url"] = (el.text or "").strip()

    faltan = [c for c in CAMPOS_DTE + ["url"] if not datos.get(c)]
    if faltan:
        raise ValueError("faltan campos: " + ", ".join(faltan))
    return datos


def generar(xml_path, carpeta_salida):
    d = extraer(xml_path)
    linea = "|".join(["OK", RUT_EMISOR, d["TipoDTE"], d["Folio"],
                      d["FchEmis"], d["RUTRecep"], d["url"]]) + "|\r"
    destino = carpeta_salida / f"{d['TipoDTE']}_{d['Folio']}.txt"
    destino.write_bytes(linea.encode("latin-1"))
    return destino


def main():
    base = Path(__file__).resolve().parent.parent
    ap = argparse.ArgumentParser(description="Genera logs TipoDTE_Folio.txt desde XML de CA4XML.")
    ap.add_argument("entradas", nargs="*", help="Archivos .xml o carpetas (por defecto ..\\datos)")
    ap.add_argument("-o", "--salida", help="Carpeta donde dejar los .txt (por defecto ..\\salida)")
    args = ap.parse_args()

    entradas = [Path(e) for e in args.entradas] or [base / "datos"]
    salida = Path(args.salida) if args.salida else base / "salida"
    salida.mkdir(parents=True, exist_ok=True)

    xmls = []
    for e in entradas:
        if e.is_dir():
            xmls += sorted(e.glob("*.xml"))
        else:
            xmls.append(e)

    ok = errores = 0
    for x in xmls:
        if x.stat().st_size == 0:
            print(f"OMITIDO  {x.name}: archivo vacio")
            continue
        try:
            destino = generar(x, salida)
            print(f"OK       {x.name} -> {destino}")
            ok += 1
        except Exception as ex:
            print(f"ERROR    {x.name}: {ex}")
            errores += 1

    print(f"\nListo: {ok} generados, {errores} con error. Salida en: {salida}")
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main())
