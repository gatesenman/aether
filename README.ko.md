# Aether Language

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · **한국어** · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

사람과 에이전트가 공유하는 프로그래밍 언어, 런타임, IDE

**최신 릴리스:** [v0.6.0](https://github.com/gatesenman/aether/releases/tag/v0.6.0)

**0.6.0** · 사람과 에이전트가 공유하는 프로그래밍 언어, 런타임, IDE: 하나의 `.ae` 파일이 데이터베이스, 백엔드 API, UI를 함께 설명합니다.

- `.ae` 소스 파일은 형식, 제네릭, 클로저, 대수적 데이터 형식, 패턴 일치, 예외, 동시성, 이펙트 시스템을 다룹니다.
- 에이전트 지향 도구 체인: JSON IR, 구조화된 진단, 구조화된 패치 프로토콜, MCP 접근(`aether mcp`), AGENTS.md를 생성하는 `aether agents -w`.
- 사람–에이전트 협업을 위한 Aether Studio(웹 IDE)와 VS Code 확장.
- 0.6.0은 오류 코드 57개의 중국어 설명(`aether explain` / `aether errors`), `aether migrate`, OpenAPI 3.1 내보내기(`aether openapi`)를 추가합니다.
- `native/` 아래의 선택적 네이티브 Go 런타임. 브라우저는 필요 없습니다.

- 언어와 Python 도구 체인(Python 3.9+ 필요)
- 네이티브 런타임: Go 1.26+
- 편집기: VS Code 확장과 웹 IDE

소스는 저장소 루트에 있습니다. 이 저장소에는 미리 빌드된 설치 프로그램이 포함되지 않습니다. Windows 설치 마법사 소스는 [`installer/nsis/`](installer/nsis/)에 있습니다. [源码说明.md](源码说明.md)와 [Windows 설치 안내](docs/windows-install.md)를 보세요.

```bash
./install.sh
install.bat

```

## 스크린샷

![Aether IDE: 편집기, 실시간 미리보기, 어시스턴트](docs/screenshots/v04-aether-ide.png)

*Aether IDE: 편집기, 실시간 미리보기, 어시스턴트*

![Aether Studio: 할 일 앱의 실시간 미리보기](docs/screenshots/studio.png)

*Aether Studio: 할 일 앱의 실시간 미리보기*

![프로젝트 열림: 모델 트리와 README 미리보기](docs/screenshots/v05-project-opened.png)

*프로젝트 열림: 모델 트리와 README 미리보기*

## 기능

- `.ae` 소스 파일은 형식, 제네릭, 클로저, 대수적 데이터 형식, 패턴 일치, 예외, 동시성, 이펙트 시스템을 다룹니다.
- 에이전트 지향 도구 체인: JSON IR, 구조화된 진단, 구조화된 패치 프로토콜, MCP 접근(`aether mcp`), AGENTS.md를 생성하는 `aether agents -w`.
- 사람·에이전트 협업을 위한 Aether Studio(웹 IDE)와 VS Code 확장입니다.
- 0.6.0은 오류 코드 57개의 중국어 설명(`aether explain` / `aether errors`), `aether migrate`, OpenAPI 3.1 내보내기(`aether openapi`)를 더합니다.
- `native/` 아래의 선택적 네이티브 Go 런타임. 브라우저는 필요하지 않습니다.

## 요구 사항

- 언어와 Python 도구 모음(Python 3.9+ 필요)
- 네이티브 런타임: Go 1.26+
- 편집기: VS Code 확장과 웹 IDE

## 설치

소스는 저장소 루트에 있습니다. 이 저장소에는 미리 빌드된 설치 프로그램이 포함되지 않습니다. Windows 설치 마법사 소스는 [`installer/nsis/`](installer/nsis/)에 있습니다. [源码说明.md](源码说明.md)와 [Windows 설치 안내](docs/windows-install.md)를 보세요.


## 기술 스택

- 언어와 Python 도구 모음(Python 3.9 이상 필요)
- 네이티브 런타임: Go 1.26+
- 편집기: VS Code 확장과 웹 IDE

## 기여

이슈와 풀 리퀘스트를 환영합니다. 자세한 내용은 [CONTRIBUTING.md](CONTRIBUTING.md)를 참고하세요. [SECURITY.md](SECURITY.md)가 있으면 그 안내에 따라 보안 문제를 비공개로 보고하고, 참여 시 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)를 지켜 주세요.

## 라이선스

이 저장소에는 LICENSE 파일이 없어 라이선스가 지정되지 않았습니다.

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

