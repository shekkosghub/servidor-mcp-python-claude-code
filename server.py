import logging
from pathlib import Path

from mcp.server.fastmcp import FastMCP

# Configuramos logging hacia stderr; nunca uses print() en transporte stdio
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("estimador-mcp")

mcp = FastMCP("estimador-proyectos")


@mcp.tool()
def calcular_presupuesto(
    horas_estimadas: float,
    tarifa_hora_usd: float,
    margen_contingencia_pct: float = 15.0,
) -> dict:
    """Calcula el presupuesto total de una tarea técnica en USD.

    Args:
        horas_estimadas: Horas base de desarrollo (debe ser mayor a 0).
        tarifa_hora_usd: Tarifa por hora en dólares estadounidenses.
        margen_contingencia_pct: Porcentaje adicional para imprevistos (por defecto 15%).
    """
    if horas_estimadas <= 0 or tarifa_hora_usd <= 0:
        raise ValueError("Las horas estimadas y la tarifa por hora deben ser mayores a 0.")
    if not 0 <= margen_contingencia_pct <= 100:
        raise ValueError("El margen de contingencia debe estar entre 0 y 100.")
    subtotal = horas_estimadas * tarifa_hora_usd
    contingencia = subtotal * (margen_contingencia_pct / 100)
    total = round(subtotal + contingencia, 2)
    logger.info("Presupuesto calculado: %.2f USD", total)
    return {
        "horas_base": horas_estimadas,
        "subtotal_usd": round(subtotal, 2),
        "contingencia_usd": round(contingencia, 2),
        "total_usd": total,
    }


@mcp.tool()
def inspeccionar_archivo(ruta_archivo: str) -> dict:
    """Devuelve tamaño en bytes y conteo de líneas de un archivo de texto local.

    Args:
        ruta_archivo: Ruta absoluta o relativa al directorio de trabajo actual.
    """
    ruta = Path(ruta_archivo).expanduser()
    if not ruta.exists() or not ruta.is_file():
        raise ValueError(f"No se encontró un archivo válido en: {ruta}")
    try:
        lineas = ruta.read_text(encoding="utf-8").splitlines()
    except UnicodeDecodeError as exc:
        raise ValueError(f"El archivo no parece ser texto UTF-8 legible: {exc}") from exc
    return {
        "archivo": str(ruta.resolve()),
        "tamano_bytes": ruta.stat().st_size,
        "total_lineas": len(lineas),
    }


if __name__ == "__main__":
    mcp.run(transport="stdio")
