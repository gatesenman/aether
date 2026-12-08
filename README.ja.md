# Aether Language

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · **日本語** · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

人間とエージェントが共有するプログラミング言語、ランタイム、IDE

**最新リリース:** [v0.6.0](https://github.com/gatesenman/aether/releases/tag/v0.6.0)

**0.6.0** · 人とエージェントが共有するプログラミング言語、ランタイム、IDE：一つの `.ae` ファイルがデータベース、バックエンド API、UI をまとめて記述します。

- `.ae` ソースファイルは、型、ジェネリクス、クロージャ、代数的データ型、パターン照合、例外、並行性、エフェクトシステムをカバーします。
- エージェント向けツールチェーン：JSON IR、構造化診断、構造化パッチプロトコル、MCP アクセス（`aether mcp`）、`AGENTS.md` を生成する `aether agents -w`。
- 人–エージェント共同作業向けの Aether Studio（Web IDE）と VS Code 拡張。
- 0.6.0 は 57 のエラーコードの中国語説明（`aether explain` / `aether errors`）、`aether migrate`、OpenAPI 3.1 書き出し（`aether openapi`）を追加します。
- `native/` 配下の任意のネイティブ Go ランタイム。ブラウザは不要です。

- 言語と Python ツールチェーン（Python 3.9+ が必要）
- ネイティブランタイム：Go 1.26+
- 編集器：VS Code 拡張と Web IDE

ソースはリポジトリのルートにあります。本リポジトリに事前構築のインストーラーは含まれません。Windows セットアップウィザードのソースは [`installer/nsis/`](installer/nsis/) にあります。[源码说明.md](源码说明.md) と [Windows インストール説明](docs/windows-install.md) を参照してください。

```bash
./install.sh
install.bat

```

## スクリーンショット

![Aether IDE（エディター、ライブプレビュー、アシスタント）](docs/screenshots/v04-aether-ide.png)

*Aether IDE（エディター、ライブプレビュー、アシスタント）*

![Aether Studio（ToDo アプリのライブプレビュー）](docs/screenshots/studio.png)

*Aether Studio（ToDo アプリのライブプレビュー）*

![プロジェクトを開いた状態（モデルツリーと README プレビュー）](docs/screenshots/v05-project-opened.png)

*プロジェクトを開いた状態（モデルツリーと README プレビュー）*

## 機能

- `.ae` ソースファイルは、型、ジェネリクス、クロージャ、代数的データ型、パターン照合、例外、並行性、エフェクトシステムをカバーします。
- エージェント向けツールチェーン：JSON IR、構造化診断、構造化パッチプロトコル、MCP アクセス（`aether mcp`）、`aether agents -w` による AGENTS.md の生成。
- 人間とエージェントの協働向けの Aether Studio（Web IDE）と VS Code 拡張です。
- 0.6.0 は 57 のエラーコードの中国語説明（`aether explain` / `aether errors`）、`aether migrate`、OpenAPI 3.1 の書き出し（`aether openapi`）を加えます。
- `native/` 配下の任意のネイティブ Go ランタイム。ブラウザは不要です。

## 動作環境

- 言語と Python ツールチェイン（Python 3.9+ が必要）
- ネイティブ実行環境：Go 1.26+
- エディター：VS Code 拡張と Web IDE

## インストール

ソースはリポジトリのルートにあります。本リポジトリに事前構築のインストーラーは含まれません。Windows セットアップウィザードのソースは [`installer/nsis/`](installer/nsis/) にあります。[源码说明.md](源码说明.md) と [Windows インストール説明](docs/windows-install.md) を参照してください。


## 技術スタック

- 言語と Python ツールチェーン（Python 3.9 以上が必要）
- ネイティブランタイム：Go 1.26+
- エディタ：VS Code 拡張と Web IDE

## 貢献

Issue とプルリクエストを歓迎します。詳細は [CONTRIBUTING.md](CONTRIBUTING.md) を参照してください。 [SECURITY.md](SECURITY.md) がある場合は、その手順に従ってセキュリティ問題を非公開で報告し、参加時は [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) を守ってください。

## ライセンス

このリポジトリには LICENSE ファイルがなく、ライセンスは未指定です。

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

