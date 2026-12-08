# Aether Language

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · **Français** · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

Un langage de programmation, un runtime et un IDE partagés par les humains et les agents

**Dernière version:** [v0.6.0](https://github.com/gatesenman/aether/releases/tag/v0.6.0)

**0.6.0** · Un langage de programmation, un environnement d'exécution et un IDE partagés par les humains et les agents : un fichier `.ae` décrit ensemble la base de données, l'API serveur et l'IU.

- Un fichier source `.ae` couvre les types, les génériques, les fermetures, les types de données algébriques, le filtrage par motif, les exceptions, la concurrence et un système d'effets.
- Chaîne d'outils orientée agents : IR JSON, diagnostics structurés, un protocole de rustines structuré, l'accès MCP (`aether mcp`) et `aether agents -w` pour générer AGENTS.md.
- Aether Studio (IDE web) et une extension VS Code pour la collaboration humain–agent.
- 0.6.0 ajoute des explications en chinois pour 57 codes d'erreur (`aether explain` / `aether errors`), `aether migrate` et l'export OpenAPI 3.1 (`aether openapi`).
- Environnement d'exécution Go natif facultatif sous `native/`, sans exiger de navigateur.

- Langage et chaîne d'outils Python (Python 3.9+ requis)
- Environnement d'exécution natif : Go 1.26+
- Éditeurs : extension VS Code et IDE web

Les sources sont à la racine du dépôt. Ce dépôt ne contient pas d'installeurs préconstruits. Les sources de l'assistant d'installation Windows sont dans [`installer/nsis/`](installer/nsis/) ; voir [源码说明.md](源码说明.md) et [instructions d'installation Windows](docs/windows-install.md).

```bash
./install.sh
install.bat

```

## Captures d'écran

![Aether IDE avec éditeur, aperçu en direct et assistant](docs/screenshots/v04-aether-ide.png)

*Aether IDE avec éditeur, aperçu en direct et assistant*

![Aether Studio avec aperçu en direct de l’application de tâches](docs/screenshots/studio.png)

*Aether Studio avec aperçu en direct de l’application de tâches*

![Projet ouvert, avec l’arbre du modèle et l’aperçu du README](docs/screenshots/v05-project-opened.png)

*Projet ouvert, avec l’arbre du modèle et l’aperçu du README*

## Fonctionnalités

- Un fichier source `.ae` couvre les types, les génériques, les fermetures, les types de données algébriques, le filtrage par motif, les exceptions, la concurrence et un système d'effets.
- Chaîne d'outils orientée agents : IR JSON, diagnostics structurés, un protocole de correctifs structuré, accès MCP (`aether mcp`) et `aether agents -w` pour générer AGENTS.md.
- Aether Studio (IDE Web) et une extension VS Code pour la collaboration humain–agent.
- 0.6.0 ajoute des explications en chinois pour 57 codes d'erreur (`aether explain` / `aether errors`), `aether migrate` et l'export OpenAPI 3.1 (`aether openapi`).
- Un runtime Go natif facultatif sous `native/`, sans nécessiter de navigateur.

## Prérequis

- Langage et chaîne d'outils Python (Python 3.9+ requis)
- Runtime natif : Go 1.26+
- Éditeurs : une extension VS Code et un IDE web

## Installation

Les sources sont à la racine du dépôt. Ce dépôt ne contient pas d'installeurs préconstruits. Les sources de l'assistant d'installation Windows sont dans [`installer/nsis/`](installer/nsis/) ; voir [源码说明.md](源码说明.md) et [instructions d'installation Windows](docs/windows-install.md).


## Pile technique

- Langage et chaîne d'outils Python (Python 3.9+ requis)
- Runtime natif : Go 1.26+
- Éditeur : extension VS Code et IDE web

## Contribution

Les issues et les pull requests sont les bienvenues. Voir [CONTRIBUTING.md](CONTRIBUTING.md). Si [SECURITY.md](SECURITY.md) existe, signalez les problèmes de sécurité en privé selon ce document, et respectez [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) lorsque vous participez.

## Licence

Ce dépôt n'inclut pas de fichier LICENSE ; la licence n'est donc pas spécifiée.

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

