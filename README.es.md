# Aether Language

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Español** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

Un lenguaje de programación, un tiempo de ejecución y un IDE compartidos por personas y agentes

**Última versión:** [v0.6.0](https://github.com/gatesenman/aether/releases/tag/v0.6.0)

**0.6.0** · Un lenguaje de programación, un tiempo de ejecución y un IDE compartidos por personas y agentes: un archivo `.ae` describe juntos la base de datos, la API del servidor y la IU.

- Un archivo fuente `.ae` cubre tipos, genéricos, cierres, tipos de datos algebraicos, coincidencia de patrones, excepciones, concurrencia y un sistema de efectos.
- Cadena de herramientas orientada a agentes: IR JSON, diagnósticos estructurados, un protocolo de parches estructurado, acceso MCP (`aether mcp`) y `aether agents -w` para generar AGENTS.md.
- Aether Studio (IDE web) y una extensión de VS Code para la colaboración persona–agente.
- 0.6.0 añade explicaciones en chino de 57 códigos de error (`aether explain` / `aether errors`), `aether migrate` y exportación OpenAPI 3.1 (`aether openapi`).
- Tiempo de ejecución Go nativo opcional bajo `native/`, sin requerir un navegador.

- Lenguaje y cadena de herramientas Python (se requiere Python 3.9+)
- Tiempo de ejecución nativo: Go 1.26+
- Editores: extensión de VS Code e IDE web

El código está en la raíz del repositorio. Este repositorio no incluye instaladores precompilados. El código del asistente de instalación de Windows está en [`installer/nsis/`](installer/nsis/); véase [源码说明.md](源码说明.md) y [instrucciones de instalación de Windows](docs/windows-install.md).

```bash
./install.sh
install.bat

```

## Capturas de pantalla

![Aether IDE con editor, vista previa en vivo y asistente](docs/screenshots/v04-aether-ide.png)

*Aether IDE con editor, vista previa en vivo y asistente*

![Aether Studio con vista previa en vivo de la app de tareas](docs/screenshots/studio.png)

*Aether Studio con vista previa en vivo de la app de tareas*

![Proyecto abierto, con el árbol del modelo y la vista previa del README](docs/screenshots/v05-project-opened.png)

*Proyecto abierto, con el árbol del modelo y la vista previa del README*

## Funciones

- Un archivo fuente `.ae` cubre tipos, genéricos, cierres, tipos de datos algebraicos, coincidencia de patrones, excepciones, concurrencia y un sistema de efectos.
- Cadena de herramientas orientada a agentes: IR JSON, diagnósticos estructurados, un protocolo de parches estructurado, acceso MCP (`aether mcp`) y `aether agents -w` para generar AGENTS.md.
- Aether Studio (IDE web) y una extensión de VS Code para la colaboración entre personas y agentes.
- 0.6.0 añade explicaciones en chino para 57 códigos de error (`aether explain` / `aether errors`), `aether migrate` y la exportación OpenAPI 3.1 (`aether openapi`).
- Un tiempo de ejecución Go nativo opcional bajo `native/`, sin requerir un navegador.

## Requisitos

- Lenguaje y cadena de herramientas Python (se requiere Python 3.9+)
- Entorno nativo: Go 1.26+
- Editores: una extensión de VS Code y un IDE web

## Instalación

El código está en la raíz del repositorio. Este repositorio no incluye instaladores precompilados. El código del asistente de instalación de Windows está en [`installer/nsis/`](installer/nsis/); véase [源码说明.md](源码说明.md) y [instrucciones de instalación de Windows](docs/windows-install.md).


## Stack tecnológico

- Lenguaje y cadena de herramientas Python (se requiere Python 3.9+)
- Tiempo de ejecución nativo: Go 1.26+
- Editor: extensión de VS Code e IDE web

## Contribuir

Se aceptan incidencias y solicitudes de incorporación. Consulte [CONTRIBUTING.md](CONTRIBUTING.md). Si existe [SECURITY.md](SECURITY.md), informe los problemas de seguridad en privado según ese documento, y siga [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) al participar.

## Licencia

Este repositorio no incluye un archivo LICENSE, por lo que la licencia no está especificada.

## 版本检查与更新

- **当前版本**：见本仓库 `package.json` / `VERSION` / 应用关于对话框中的版本号。
- **检查最新版**：打开 [GitHub Releases](https://github.com/gatesenman/aether/releases/latest)，或在桌面应用中使用 **帮助 → 检查更新…**（若提供）。
- **在线更新**：桌面安装版可从关于/帮助入口下载最新 Release 安装包并打开安装；库与 CLI 请使用对应包管理器或 `git pull` 后按文档重新安装。
- **命令行检查（可选）**：

```bash
curl -s https://api.github.com/repos/gatesenman/aether/releases/latest | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('tag_name'), d.get('html_url'))"
```

## 版权说明

Copyright © 2026 gaosichun540（ken · https://x.com/gaosichun540）

