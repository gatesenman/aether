# Aether Language

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · **Русский**

Язык программирования, среда выполнения и IDE, общие для людей и агентов

**Последний выпуск:** [v0.6.0](https://github.com/gatesenman/aether/releases/tag/v0.6.0)

**0.6.0** · Язык программирования, среда выполнения и IDE, общие для людей и агентов: один файл `.ae` описывает вместе базу данных, серверное API и интерфейс.

- Исходный файл `.ae` охватывает типы, обобщения, замыкания, алгебраические типы данных, сопоставление с образцом, исключения, параллельность и систему эффектов.
- Инструментарий для агентов: JSON IR, структурированная диагностика, структурированный протокол патчей, доступ MCP (`aether mcp`) и `aether agents -w` для генерации AGENTS.md.
- Aether Studio (веб-IDE) и расширение VS Code для сотрудничества человека и агента.
- 0.6.0 добавляет китайские объяснения для 57 кодов ошибок (`aether explain` / `aether errors`), `aether migrate` и экспорт OpenAPI 3.1 (`aether openapi`).
- Необязательная нативная среда выполнения Go в `native/`, без необходимости в браузере.

- Язык и инструментарий Python (нужен Python 3.9+)
- Нативная среда выполнения: Go 1.26+
- Редакторы: расширение VS Code и веб-IDE

Исходный код в корне репозитория. В этом репозитории заранее собранных установщиков нет. Исходники мастера установки Windows находятся в [`installer/nsis/`](installer/nsis/); см. [源码说明.md](源码说明.md) и [инструкции по установке в Windows](docs/windows-install.md).

```bash
./install.sh
install.bat

```

## Снимки экрана

![Aether IDE: редактор, живой предпросмотр и ассистент](docs/screenshots/v04-aether-ide.png)

*Aether IDE: редактор, живой предпросмотр и ассистент*

![Aether Studio с живым предпросмотром приложения задач](docs/screenshots/studio.png)

*Aether Studio с живым предпросмотром приложения задач*

![Открытый проект: дерево модели и предпросмотр README](docs/screenshots/v05-project-opened.png)

*Открытый проект: дерево модели и предпросмотр README*

## Возможности

- Исходный файл `.ae` охватывает типы, обобщения, замыкания, алгебраические типы данных, сопоставление с образцом, исключения, параллельность и систему эффектов.
- Ориентированная на агентов цепочка инструментов: JSON IR, структурированная диагностика, структурированный протокол патчей, доступ MCP (`aether mcp`) и `aether agents -w` для генерации AGENTS.md.
- Aether Studio (веб-IDE) и расширение VS Code для сотрудничества человека и агента.
- 0.6.0 добавляет китайские пояснения к 57 кодам ошибок (`aether explain` / `aether errors`), `aether migrate` и экспорт OpenAPI 3.1 (`aether openapi`).
- Необязательная собственная среда выполнения Go в `native/`, без требования браузера.

## Требования

- Язык и инструментарий Python (нужен Python 3.9+)
- Нативная среда: Go 1.26+
- Редакторы: расширение VS Code и веб-IDE

## Установка

Исходный код в корне репозитория. В этом репозитории заранее собранных установщиков нет. Исходники мастера установки Windows находятся в [`installer/nsis/`](installer/nsis/); см. [源码说明.md](源码说明.md) и [инструкции по установке в Windows](docs/windows-install.md).


## Технологии

- Язык и набор инструментов Python (требуется Python 3.9+)
- Нативная среда выполнения: Go 1.26+
- Редактор: расширение VS Code и веб-IDE

## Участие

Приветствуются обращения и запросы на слияние. См. [CONTRIBUTING.md](CONTRIBUTING.md). Если есть [SECURITY.md](SECURITY.md), сообщайте о проблемах безопасности конфиденциально по описанной там процедуре и соблюдайте [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## Лицензия

В этом репозитории нет файла LICENSE, поэтому лицензия не указана.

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

