# Aether Language

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · **Deutsch** · [Português](README.pt.md) · [Русский](README.ru.md)

Eine Programmiersprache, Laufzeit und IDE, die Menschen und Agenten gemeinsam nutzen

**Aktuelle Version:** [v0.6.0](https://github.com/gatesenman/aether/releases/tag/v0.6.0)

**0.6.0** · Eine von Menschen und Agenten geteilte Programmiersprache, Laufzeit und IDE: eine `.ae`-Datei beschreibt Datenbank, Backend-API und Oberfläche gemeinsam.

- Eine `.ae`-Quelldatei umfasst Typen, Generics, Closures, algebraische Datentypen, Musterabgleich, Ausnahmen, Nebenläufigkeit und ein Effekt-System.
- Agentenorientierte Werkzeugkette: JSON-IR, strukturierte Diagnosen, ein strukturiertes Patch-Protokoll, MCP-Zugriff (`aether mcp`) und `aether agents -w` zum Erzeugen von AGENTS.md.
- Aether Studio (Web-IDE) und eine VS-Code-Erweiterung für die Zusammenarbeit Mensch–Agent.
- 0.6.0 fügt chinesische Erklärungen für 57 Fehlercodes hinzu (`aether explain` / `aether errors`), `aether migrate` und den OpenAPI-3.1-Export (`aether openapi`).
- Optionale native Go-Laufzeit unter `native/`, ohne einen Browser zu benötigen.

- Sprache und Python-Werkzeugkette (Python 3.9+ erforderlich)
- Native Laufzeit: Go 1.26+
- Editoren: VS-Code-Erweiterung und Web-IDE

Der Quellcode liegt im Wurzelverzeichnis des Repositories. Dieses Repository enthält keine vorgefertigten Installer. Der Quellcode des Windows-Setup-Assistenten liegt in [`installer/nsis/`](installer/nsis/); siehe [源码说明.md](源码说明.md) und [Windows-Installationshinweise](docs/windows-install.md).

```bash
./install.sh
install.bat

```

## Screenshots

![Aether-IDE mit Editor, Live-Vorschau und Assistent](docs/screenshots/v04-aether-ide.png)

*Aether-IDE mit Editor, Live-Vorschau und Assistent*

![Aether Studio mit Live-Vorschau der Aufgaben-App](docs/screenshots/studio.png)

*Aether Studio mit Live-Vorschau der Aufgaben-App*

![Geöffnetes Projekt mit Modellbaum und README-Vorschau](docs/screenshots/v05-project-opened.png)

*Geöffnetes Projekt mit Modellbaum und README-Vorschau*

## Funktionen

- Eine `.ae`-Quelldatei umfasst Typen, Generics, Closures, algebraische Datentypen, Musterabgleich, Ausnahmen, Nebenläufigkeit und ein Effekt-System.
- Agentenorientierte Werkzeugkette: JSON-IR, strukturierte Diagnosen, ein strukturiertes Patch-Protokoll, MCP-Zugang (`aether mcp`) und `aether agents -w` zum Erzeugen von AGENTS.md.
- Aether Studio (Web-IDE) und eine VS-Code-Erweiterung für die Zusammenarbeit von Mensch und Agent.
- 0.6.0 fügt chinesische Erklärungen für 57 Fehlercodes hinzu (`aether explain` / `aether errors`), `aether migrate` und den OpenAPI-3.1-Export (`aether openapi`).
- Eine optionale native Go-Laufzeit unter `native/`, ohne dass ein Browser nötig ist.

## Voraussetzungen

- Sprache und Python-Werkzeugkette (Python 3.9+ erforderlich)
- Native Laufzeit: Go 1.26+
- Editoren: eine VS-Code-Erweiterung und eine Web-IDE

## Installation

Der Quellcode liegt im Wurzelverzeichnis des Repositories. Dieses Repository enthält keine vorgefertigten Installer. Der Quellcode des Windows-Setup-Assistenten liegt in [`installer/nsis/`](installer/nsis/); siehe [源码说明.md](源码说明.md) und [Windows-Installationshinweise](docs/windows-install.md).


## Technik

- Sprache und Python-Werkzeugkette (Python 3.9+ erforderlich)
- Native Laufzeit: Go 1.26+
- Editor: VS-Code-Erweiterung und Web-IDE

## Mitwirken

Issues und Pull Requests sind willkommen. Siehe [CONTRIBUTING.md](CONTRIBUTING.md). Falls [SECURITY.md](SECURITY.md) vorhanden ist, melden Sie Sicherheitsprobleme vertraulich gemäß dieser Datei, und halten Sie sich beim Mitwirken an [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## Lizenz

Dieses Repository enthält keine LICENSE-Datei; die Lizenz ist daher nicht angegeben.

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

