# 🔌 Módulo 7: Model Context Protocol (MCP)

> **Sesión 13** — Curso de Desarrollo de Agentes de IA Generativa
> Tutorial práctico para aprender a crear y conectar servidores MCP con modelos de lenguaje.

---

## 📌 ¿Qué es MCP?

El **Model Context Protocol (MCP)** es un protocolo abierto desarrollado por Anthropic que permite a los modelos de lenguaje (LLMs) conectarse de forma estandarizada con herramientas externas, bases de datos, APIs y fuentes de datos.

Piensa en MCP como un **"USB para IA"**: define una interfaz común para que cualquier LLM pueda usar cualquier herramienta sin necesidad de integraciones personalizadas.

```
┌─────────────┐        MCP         ┌──────────────────┐
│  LLM / Host │ ◄────────────────► │  Servidor MCP     │
│  (Claude,   │                    │  (Tools, Data,    │
│   GPT, etc) │                    │   APIs, DB...)    │
└─────────────┘                    └──────────────────┘
```

### ¿Qué puede hacer un servidor MCP?

- 🛠️ **Tools** — Exponer funciones que el LLM puede invocar
- 📄 **Resources** — Compartir archivos y datos de contexto
- 💬 **Prompts** — Proveer plantillas de prompts reutilizables

---

## 🗂️ Estructura del Repositorio

```
Modulo7_MCP/
│
├── anthropicmcpdemo/     # Demo usando la SDK de Anthropic directamente con MCP
├── claudemcpdemo/        # Demo de MCP integrado con Claude Desktop
├── fatsmcpdemo/          # Demo con servidor MCP personalizado (FATS)
├── drafts/               # Borradores y experimentos
│
├── pyproject.toml        # Configuración del proyecto Python
├── requirements.txt      # Dependencias del proyecto
├── uv.lock               # Lockfile de uv (gestor de paquetes)
├── .python-version       # Versión de Python requerida
├── .gitignore
└── README.md
```

---

## 🚀 Demos Incluidas

### 1. `anthropicmcpdemo` — MCP con la SDK de Anthropic
Ejemplo de cómo crear un servidor MCP y conectarlo directamente usando la SDK oficial de Anthropic en Python. Ideal para entender el protocolo desde cero.

### 2. `claudemcpdemo` — MCP con Claude Desktop
Demo de cómo configurar un servidor MCP local y conectarlo a **Claude Desktop**, la app de escritorio de Anthropic, para extender sus capacidades con herramientas personalizadas.

### 3. `fatsmcpdemo` — Servidor MCP Personalizado
Implementación de un servidor MCP con herramientas propias, mostrando cómo exponer funciones reales (como consultas a datos financieros o servicios externos) a un LLM a través del protocolo MCP.

---

## ⚙️ Requisitos e Instalación

### Prerrequisitos

- Python 3.11 o superior
- [`uv`](https://docs.astral.sh/uv/) (gestor de paquetes recomendado)
- Cuenta en [Anthropic](https://console.anthropic.com/) con una API Key
- Claude Desktop *(opcional, para la demo `claudemcpdemo`)*

### Instalación con `uv` (recomendado)

```bash
# 1. Clona el repositorio
git clone https://github.com/alzamoralabs/Modulo7_MCP.git
cd Modulo7_MCP

# 2. Instala uv si no lo tienes
curl -LsSf https://astral.sh/uv/install.sh | sh

# 3. Crea el entorno e instala dependencias
uv sync
```

### Instalación con pip (alternativa)

```bash
# 1. Clona el repositorio
git clone https://github.com/alzamoralabs/Modulo7_MCP.git
cd Modulo7_MCP

# 2. Crea un entorno virtual
python -m venv venv
source venv/bin/activate       # Linux/macOS
# venv\Scripts\activate        # Windows

# 3. Instala las dependencias
pip install -r requirements.txt
```

### Variables de entorno

Crea un archivo `.env` en la raíz del proyecto:

```env
ANTHROPIC_API_KEY=sk-ant-...
```

---

## 🧪 Cómo ejecutar cada demo

### Demo 1: anthropicmcpdemo

```bash
cd anthropicmcpdemo
uv run python main.py
```

### Demo 2: claudemcpdemo (con Claude Desktop)

1. Asegúrate de tener [Claude Desktop](https://claude.ai/download) instalado
2. Edita el archivo de configuración de Claude Desktop:

```json
// ~/Library/Application Support/Claude/claude_desktop_config.json  (macOS)
// %APPDATA%\Claude\claude_desktop_config.json                       (Windows)
{
  "mcpServers": {
    "mi-servidor": {
      "command": "uv",
      "args": ["run", "python", "/ruta/absoluta/Modulo7_MCP/claudemcpdemo/server.py"]
    }
  }
}
```

3. Reinicia Claude Desktop — verás el icono 🔌 indicando que el servidor MCP está activo

### Demo 3: fatsmcpdemo

```bash
cd fatsmcpdemo
uv run python server.py
```

---

## 📚 Conceptos Clave

### Arquitectura MCP

```
┌─────────────────────────────────────────────┐
│                   HOST                       │
│  (Claude Desktop / tu app con la SDK)        │
│                                              │
│   ┌──────────┐      ┌──────────────────┐    │
│   │  Claude  │◄────►│   MCP Client     │    │
│   │   LLM    │      └────────┬─────────┘    │
│   └──────────┘               │ MCP Protocol  │
└──────────────────────────────┼──────────────┘
                                │
                    ┌───────────▼──────────┐
                    │     MCP Server        │
                    │  ┌────────────────┐  │
                    │  │  Tools         │  │
                    │  │  Resources     │  │
                    │  │  Prompts       │  │
                    │  └────────────────┘  │
                    └──────────────────────┘
```

### Crear un servidor MCP en Python

```python
from mcp.server.fastmcp import FastMCP

# Inicializar el servidor
mcp = FastMCP("Mi Servidor MCP")

# Definir una herramienta (tool)
@mcp.tool()
def sumar(a: int, b: int) -> int:
    """Suma dos números enteros."""
    return a + b

# Exponer un recurso
@mcp.resource("datos://config")
def get_config() -> str:
    """Retorna la configuración del sistema."""
    return "configuración en formato texto o JSON"

# Ejecutar el servidor
if __name__ == "__main__":
    mcp.run()
```

### Conectar un cliente MCP con la SDK de Anthropic

```python
import anthropic
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def main():
    server_params = StdioServerParameters(
        command="python",
        args=["server.py"],
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            # Listar herramientas disponibles
            tools = await session.list_tools()
            print("Herramientas disponibles:", [t.name for t in tools.tools])

            # Usar las herramientas con Claude
            client = anthropic.Anthropic()
            response = client.messages.create(
                model="claude-opus-4-6",
                max_tokens=1024,
                tools=tools.tools,
                messages=[{"role": "user", "content": "¿Cuánto es 5 + 3?"}]
            )
            print(response)
```

---

## 🗺️ Flujo de Aprendizaje Sugerido

```
1. Teoría MCP          →  ¿Qué es y por qué importa?
        ↓
2. anthropicmcpdemo    →  Crear tu primer servidor MCP
        ↓
3. fatsmcpdemo         →  Servidor con herramientas reales
        ↓
4. claudemcpdemo       →  Integración con Claude Desktop
        ↓
5. Tu propio MCP       →  Crear un servidor personalizado
```

---

## 📖 Recursos Adicionales

- [Documentación oficial de MCP](https://modelcontextprotocol.io)
- [SDK de Python para MCP](https://github.com/modelcontextprotocol/python-sdk)
- [Lista de servidores MCP de la comunidad](https://github.com/modelcontextprotocol/servers)
- [Documentación de Anthropic sobre MCP](https://docs.anthropic.com/en/docs/agents-and-tools/mcp)
- [Claude Desktop](https://claude.ai/download)

---

## 🤝 Contribuciones

¡Las contribuciones son bienvenidas! Si encuentras un error o tienes alguna mejora:

1. Haz un fork del repositorio
2. Crea una rama: `git checkout -b feature/mi-mejora`
3. Realiza tus cambios y haz commit: `git commit -m 'feat: descripción del cambio'`
4. Sube los cambios: `git push origin feature/mi-mejora`
5. Abre un Pull Request

---

## 📄 Licencia

Este proyecto está bajo la licencia **MIT**. Consulta el archivo [LICENSE](LICENSE) para más detalles.

---

## 👤 Autor

**alzamoralabs**  
🔗 [GitHub](https://github.com/alzamoralabs)

---

<p align="center">Hecho con ❤️ para el aprendizaje de IA · Sesión 16</p>
