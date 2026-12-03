# Aether Language

**English** · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

A programming language, runtime, and IDE shared by humans and agents

**Latest release:** [v0.6.0](https://github.com/gatesenman/aether/releases/tag/v0.6.0)

**0.6.0** · A programming language, runtime, and IDE shared by humans and agents: one `.ae` file describes the database, backend API, and UI together.

- A `.ae` source file covers types, generics, closures, algebraic data types, pattern matching, exceptions, concurrency, and an effect system.
- Agent-oriented toolchain: JSON IR, structured diagnostics, a structured patch protocol, MCP access (`aether mcp`), and `aether agents -w` to generate AGENTS.md.
- Aether Studio (web IDE) and a VS Code extension for human–agent collaboration.
- 0.6.0 adds Chinese explanations for 57 error codes (`aether explain` / `aether errors`), `aether migrate`, and OpenAPI 3.1 export (`aether openapi`).
- Optional native Go runtime under `native/`, without requiring a browser.

- Language and Python toolchain (requires Python 3.9+)
- Native runtime: Go 1.26+
- Editors: VS Code extension and web IDE

Source is at the repository root. This repository does not include prebuilt installers. The Windows setup wizard source is in [`installer/nsis/`](installer/nsis/); see [源码说明.md](源码说明.md) and [Windows 安装说明](docs/windows-install.md).

```bash
./install.sh
install.bat

## Screenshots

![Aether IDE with editor, live preview, and assistant](docs/screenshots/v04-aether-ide.png)

*Aether IDE with editor, live preview, and assistant*

![Aether Studio with a live preview of the todo app](docs/screenshots/studio.png)

*Aether Studio with a live preview of the todo app*

![Project opened, with the model tree and README preview](docs/screenshots/v05-project-opened.png)

*Project opened, with the model tree and README preview*

## Features

- A `.ae` source file covers types, generics, closures, algebraic data types, pattern matching, exceptions, concurrency, and an effect system.
- Agent-oriented toolchain: JSON IR, structured diagnostics, a structured patch protocol, MCP access (`aether mcp`), and `aether agents -w` to generate AGENTS.md.
- Aether Studio (web IDE) and a VS Code extension for human–agent collaboration.
- 0.6.0 adds Chinese explanations for 57 error codes (`aether explain` / `aether errors`), `aether migrate`, and OpenAPI 3.1 export (`aether openapi`).
- Optional native Go runtime under `native/`, without requiring a browser.

## Requirements

- Language and Python toolchain (Python 3.9+ required)
- Native runtime: Go 1.26+
- Editors: a VS Code extension and a web IDE

## Installation

Source is at the repository root. This repository does not include prebuilt installers. The Windows setup wizard source is in [`installer/nsis/`](installer/nsis/); see [源码说明.md](源码说明.md) and [Windows 安装说明](docs/windows-install.md).

```bash

## Tech stack

- Language and Python toolchain (requires Python 3.9+)
- Native runtime: Go 1.26+
- Editor: VS Code extension and web IDE

## Contributing

Issues and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). Please report security issues privately as described in [SECURITY.md](SECURITY.md), and follow [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) when participating.

## Security

Please report vulnerabilities privately via [GitHub Security Advisories](https://github.com/gatesenman/aether/security/advisories/new). Do not open public issues for security reports. See [SECURITY.md](SECURITY.md).

## License

This project is licensed under the MIT license. See the [LICENSE](LICENSE) file for details.
