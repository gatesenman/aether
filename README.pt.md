# Aether Language

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · **Português** · [Русский](README.ru.md)

Uma linguagem de programação, um runtime e um IDE partilhados por pessoas e agentes

**Última versão:** [v0.6.0](https://github.com/gatesenman/aether/releases/tag/v0.6.0)

**0.6.0** · Uma linguagem de programação, um tempo de execução e um IDE partilhados por pessoas e agentes: um ficheiro `.ae` descreve em conjunto a base de dados, a API do servidor e a IU.

- Um ficheiro-fonte `.ae` cobre tipos, genéricos, fechos, tipos de dados algébricos, correspondência de padrões, exceções, concorrência e um sistema de efeitos.
- Cadeia de ferramentas orientada a agentes: IR JSON, diagnósticos estruturados, um protocolo de correções estruturado, acesso MCP (`aether mcp`) e `aether agents -w` para gerar AGENTS.md.
- Aether Studio (IDE web) e uma extensão VS Code para a colaboração pessoa–agente.
- A 0.6.0 acrescenta explicações em chinês para 57 códigos de erro (`aether explain` / `aether errors`), `aether migrate` e exportação OpenAPI 3.1 (`aether openapi`).
- Tempo de execução Go nativo opcional em `native/`, sem exigir um navegador.

- Linguagem e cadeia de ferramentas Python (é necessário Python 3.9+)
- Tempo de execução nativo: Go 1.26+
- Editores: extensão VS Code e IDE web

O código está na raiz do repositório. Este repositório não inclui instaladores pré-compilados. O código do assistente de instalação do Windows está em [`installer/nsis/`](installer/nsis/); ver [源码说明.md](源码说明.md) e [instruções de instalação do Windows](docs/windows-install.md).

```bash
./install.sh
install.bat

## Capturas de ecrã

![Aether IDE com editor, pré-visualização em direto e assistente](docs/screenshots/v04-aether-ide.png)

*Aether IDE com editor, pré-visualização em direto e assistente*

![Aether Studio com pré-visualização em direto da app de tarefas](docs/screenshots/studio.png)

*Aether Studio com pré-visualização em direto da app de tarefas*

![Projeto aberto, com a árvore do modelo e a pré-visualização do README](docs/screenshots/v05-project-opened.png)

*Projeto aberto, com a árvore do modelo e a pré-visualização do README*

## Funcionalidades

- Um ficheiro-fonte `.ae` cobre tipos, genéricos, fechos, tipos de dados algébricos, correspondência de padrões, exceções, concorrência e um sistema de efeitos.
- Cadeia de ferramentas orientada a agentes: IR JSON, diagnósticos estruturados, um protocolo de correções estruturado, acesso MCP (`aether mcp`) e `aether agents -w` para gerar AGENTS.md.
- Aether Studio (IDE Web) e uma extensão VS Code para a colaboração entre pessoas e agentes.
- 0.6.0 acrescenta explicações em chinês para 57 códigos de erro (`aether explain` / `aether errors`), `aether migrate` e a exportação OpenAPI 3.1 (`aether openapi`).
- Um runtime Go nativo opcional em `native/`, sem exigir um navegador.

## Requisitos

- Linguagem e cadeia de ferramentas Python (é necessário Python 3.9+)
- Ambiente nativo: Go 1.26+
- Editores: uma extensão VS Code e um IDE web

## Instalação

O código está na raiz do repositório. Este repositório não inclui instaladores pré-compilados. O código do assistente de instalação do Windows está em [`installer/nsis/`](installer/nsis/); ver [源码说明.md](源码说明.md) e [instruções de instalação do Windows](docs/windows-install.md).

```bash

## Stack tecnológica

- Linguagem e cadeia de ferramentas Python (é necessário Python 3.9+)
- Tempo de execução nativo: Go 1.26+
- Editor: extensão VS Code e IDE web

## Contribuir

Issues e pull requests são bem-vindos. Consulte [CONTRIBUTING.md](CONTRIBUTING.md). Se existir [SECURITY.md](SECURITY.md), reporte problemas de segurança em privado conforme esse ficheiro, e siga [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) ao participar.

## Licença

Este repositório não inclui um ficheiro LICENSE, pelo que a licença não está especificada.
