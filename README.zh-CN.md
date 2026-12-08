# Aether 语言

[English](README.md) · **简体中文** · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

Aether 语言 — 人与智能体共用的编程语言、运行时与 IDE

**最新发行版:** [v0.6.0](https://github.com/gatesenman/aether/releases/tag/v0.6.0)

Aether 语言 — 人与智能体共用的编程语言、运行时与 IDE / A programming language, runtime, and IDE shared by humans and agents

## 界面截图

![Aether IDE：编辑器、实时预览与智能体](docs/screenshots/v04-aether-ide.png)

*Aether IDE：编辑器、实时预览与智能体*

![Aether Studio：待办应用的实时预览](docs/screenshots/studio.png)

*Aether Studio：待办应用的实时预览*

![已打开项目：模型树与 README 预览](docs/screenshots/v05-project-opened.png)

*已打开项目：模型树与 README 预览*

## 功能特性

- 一份 `.ae` 源码覆盖类型、泛型、闭包、代数数据类型、模式匹配、异常、并发与效果系统。
- 面向智能体的工具链：JSON IR、结构化诊断、结构化补丁协议，以及 MCP 接入（`aether mcp`）和 `aether agents -w` 生成 AGENTS.md。
- Web IDE「Aether Studio」与 VS Code 扩展，支持人机协作编辑。
- 0.6.0 新增：57 个错误码中文说明（`aether explain` / `aether errors`）、`aether migrate` 数据迁移、OpenAPI 3.1 导出（`aether openapi`）。
- 可选原生 Go 运行时（`native/`），不必依赖浏览器。

## 运行环境

- 语言与 Python 工具链（需 Python 3.9+）
- 原生运行时：Go 1.26+
- 编辑器：VS Code 扩展与 Web IDE

## 安装

源码位于仓库根目录。本仓库不包含预编译安装包；Windows 图形安装向导源码在 [`installer/nsis/`](installer/nsis/)，说明见 [源码说明.md](源码说明.md) 与 [Windows 安装说明](docs/windows-install.md)。


## 技术栈

- 语言与 Python 工具链（需 Python 3.9+）
- 原生运行时：Go 1.26+
- 编辑器：VS Code 扩展与 Web IDE

## 贡献

欢迎通过 Issue 和 Pull Request 参与，详见 [CONTRIBUTING.md](CONTRIBUTING.md)。安全问题请按 [SECURITY.md](SECURITY.md) 私下报告。参与时请遵守 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。

## 安全

请通过 [GitHub Security Advisories](https://github.com/gatesenman/aether/security/advisories/new) 私下报告安全漏洞，不要在公开 Issue 中报告。详见 [SECURITY.md](SECURITY.md)。

## 许可证

本项目使用 MIT 许可证。详见 [LICENSE](LICENSE) 文件。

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

