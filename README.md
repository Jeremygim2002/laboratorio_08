# Laboratorio ADK UCV

Proyecto base para crear un agente academico con Google ADK y Poetry.

## Requisitos previos

1. Python 3.10 o superior
2. Cuenta de GitHub
3. Git instalado
4. Visual Studio Code
5. Cuenta en SonarCloud (opcional, recomendado)

## Crear el proyecto

```bash
mkdir laboratorio-adk-ucv
cd laboratorio-adk-ucv
poetry init
poetry add google-adk python-dotenv
```

## Estructura del proyecto

```text
laboratorio-adk-ucv/
|
|-- agente_ucv/
|   |-- __init__.py
|   `-- agent.py
|
|-- tests/
|   `-- test_agent.py
|
|-- .env
|-- pyproject.toml
|-- README.md
`-- .gitignore
```

## Variables de entorno

En `.env`:

```env
GOOGLE_API_KEY="TU_API_KEY"
```

## Ejecucion del agente

```bash
poetry run adk run agente_ucv
```

Interfaz web:

```bash
poetry run adk web --port 8000
```

Abrir en navegador: `http://localhost:8000`
