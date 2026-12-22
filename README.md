# Servidor MCP propio en Python para Claude Code

Ejemplo del artículo [Servidor MCP propio en Python para conectar Claude Code con tus herramientas](https://elblogdeia.blog/?p=2067).

El servidor usa FastMCP y transporte stdio. Expone dos herramientas:

- `calcular_presupuesto` calcula un presupuesto en USD con contingencia del 15 % por defecto.
- `inspeccionar_archivo` devuelve la ruta, tamaño en bytes y número de líneas de un archivo UTF-8.

## Requisitos

Python 3.11 o superior y uv. Para conectar el servidor, instala Claude Code.

## Instalación

```bash
git clone https://github.com/shekkosghub/servidor-mcp-python-claude-code.git
cd servidor-mcp-python-claude-code
uv sync
```

## Probar

```bash
uv run python -m unittest -v
uv run mcp dev server.py
```

El Inspector abre una interfaz local. En Tools, ejecuta `calcular_presupuesto` con `horas_estimadas=10` y `tarifa_hora_usd=50`. El total esperado es 575 USD. Prueba también horas negativas para verificar la validación.

## Conectar con Claude Code

Desde la carpeta del proyecto, sustituye la ruta por la ruta absoluta de tu clon.

```bash
claude mcp add estimador -s project -- uv --directory /RUTA/ABSOLUTA/AL/PROYECTO run server.py
claude mcp list
```

El alcance `project` crea un archivo `.mcp.json`. Usa `-s user` para disponibilidad en tu usuario. Dentro de Claude Code, consulta el estado con `/mcp`.

Prueba pedirle que inspeccione `server.py` y calcule un presupuesto para 4 horas a 60 USD por hora.

## Seguridad

El ejemplo permite leer archivos locales mediante rutas arbitrarias. Úsalo en un entorno local de confianza. Antes de exponerlo a otros usuarios, restringe las rutas resueltas a un directorio permitido y establece controles de acceso. No incluyas secretos en `.mcp.json`. El registro se dirige a stderr para mantener stdout disponible para el protocolo.

## Referencias

- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Documentación MCP de Claude Code](https://code.claude.com/docs/en/mcp)
