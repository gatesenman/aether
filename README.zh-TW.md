# Aether 語言

[English](README.md) · [简体中文](README.zh-CN.md) · **繁體中文** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

Aether 語言 — 人與智能體共用的編程語言、運行時與 IDE

**最新發行版:** [v0.6.0](https://github.com/gatesenman/aether/releases/tag/v0.6.0)

Aether 語言 — 人與智能體共用的編程語言、運行時與 IDE / A programming language, runtime, and IDE shared by humans and agents

## 介面截圖

![Aether IDE：編輯器、即時預覽與智能體](docs/screenshots/v04-aether-ide.png)

*Aether IDE：編輯器、即時預覽與智能體*

![Aether Studio：待辦應用的即時預覽](docs/screenshots/studio.png)

*Aether Studio：待辦應用的即時預覽*

![已打開項目：模型樹與 README 預覽](docs/screenshots/v05-project-opened.png)

*已打開項目：模型樹與 README 預覽*

## 功能特色

- 一份 `.ae` 源碼覆蓋類型、泛型、閉包、代數資料類型、模式匹配、異常、並行與效果系統。
- 面向智能體的工具鏈：JSON IR、結構化診斷、結構化補丁協議，以及 MCP 接入（`aether mcp`）和 `aether agents -w` 生成 AGENTS.md。
- Web IDE「Aether Studio」與 VS Code 擴充，支持人機協作編輯。
- 0.6.0 新增：57 個錯誤碼中文說明（`aether explain` / `aether errors`）、`aether migrate` 資料遷移、OpenAPI 3.1 匯出（`aether openapi`）。
- 可選原生 Go 運行時（`native/`），不必依賴瀏覽器。

## 執行環境

- 語言與 Python 工具鏈（需 Python 3.9+）
- 原生運行時：Go 1.26+
- 編輯器：VS Code 擴充與 Web IDE

## 安裝

源碼位於倉庫根目錄。本倉庫不包含預編譯安裝包；Windows 圖形安裝嚮導源碼在 [`installer/nsis/`](installer/nsis/)，說明見 [源碼說明.md](源码说明.md) 與 [Windows 安裝說明](docs/windows-install.md)。


## 技術棧

- 語言與 Python 工具鏈（需 Python 3.9+）
- 原生運行時：Go 1.26+
- 編輯器：VS Code 擴充與 Web IDE

## 貢獻

歡迎透過 Issue 和 Pull Request 參與，詳見 [CONTRIBUTING.md](CONTRIBUTING.md)。安全問題請按 [SECURITY.md](SECURITY.md) 私下回報。參與時請遵守 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。

## 安全性

請透過 [GitHub Security Advisories](https://github.com/gatesenman/aether/security/advisories/new) 私下回報安全漏洞，不要在公開 Issue 中回報。詳見 [SECURITY.md](SECURITY.md)。

## 授權條款

本專案使用 MIT 授權條款。詳見 [LICENSE](LICENSE) 檔案。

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

