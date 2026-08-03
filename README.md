# AI Agent & MCP Sample (LangChain × MCP × Ollama)

**Model Context Protocol (MCP)** と **LangChain**、およびローカル LLM 実行基盤 **Ollama** を組み合わせ、AI エージェントによるツール呼び出し（Tool Calling / Function Calling）と連携動作を検証するためのサンプル実装リポジトリです。  
  
MCPの練習のために作成したため、実装されているツールは「天気予報(ダミー)」「計算(足し算のみ)」の2つのみになります。

---

## 💡 特徴・ポイント

- **🔌 Model Context Protocol (MCP) の活用**
  - `mcp.server.fastmcp` を用いた軽量な MCP サーバーの実装
  - MCP クライアント経由で外部ツール（計算、天気情報など）を標準プロトコル（Stdio）で提供
- **🦜 LangChain 連携 (langchain-mcp-adapters)**
  - MCP サーバーが提供するツールを `langchain-mcp-adapters` 経由で LangChain 互換ツールへ動的に変換
  - LLM にツールをバインドし、自律的なツール選択と実行結果に基づく回答生成を実証
- **🦙 完全ローカル環境での実行 (Ollama)**
  - `ChatOllama` を利用して、ローカルで稼働する LLM モデル（例: `gemma4:e2b` など）との接続・検証
- **⚡ uv による高速な環境管理**
  - 次世代の Python パッケージマネージャー `uv` に対応

---

## 🛠 技術スタック

- **言語**: Python 3.14+
- **パッケージマネージャー**: `uv`
- **フレームワーク / ライブラリ**:
  - `mcp` (Model Context Protocol SDK)
  - `langchain`
  - `langchain-mcp-adapters`
  - `langchain-ollama`
  - `python-dotenv`
- **LLM 基盤**: Ollama

---

## 📁 ファイル構成と各役割

| ファイル名 | 役割・概要 |
| :--- | :--- |
| **`server.py`** | **MCP サーバー**<br>`FastMCP` を使用してツール（`add`, `weather` など）を定義・公開します。 |
| **`client.py`** | **MCP クライアント単体テスト**<br>`server.py` を Stdio 経由で起動し、ツールの取得やダイレクト呼び出しをテストします。 |
| **`agent_test.py`** | **エージェント統合テスト**<br>LangChain + MCP アダプター + Ollama を組み合わせて、プロンプトの解釈 ➔ MCP ツール選択 ➔ 実行 ➔ 最終回答の作成を行う一連のエージェントフローを検証します。 |
| **`llm_test.py`** | **LLM 接続テスト**<br>`ChatOllama` を用いたローカル LLM との基本対話テストスクリプトです。 |
| **`tool_test.py`** | **LangChain ツール単体テスト**<br>LangChain の `@tool` デコレータによるメタデータ定義や挙動を確認します。 |
| **`pyproject.toml`** / **`uv.lock`** | プロジェクトの依存関係および `uv` 環境設定ファイル。 |

---

## 🚀 クイックスタート

### 前提条件

1. [uv](https://github.com/astral-sh/uv) がインストールされていること
2. [Ollama](https://ollama.com/) がローカルで起動しており、対象のモデル（例: `gemma4:e2b`）がプルされていること
   ```bash
   ollama pull gemma4:e2b
   ```

### 1. 依存関係のセットアップ

```bash
uv sync
```

### 2. 各スクリプトの実行

#### ① LLM 接続確認
```bash
uv run python llm_test.py
```

#### ② MCP サーバー＆クライアント単体テスト
```bash
uv run python client.py
```

#### ③ LangChain × MCP エージェント連携テスト
```bash
uv run python agent_test.py
```

---

## 📜 ライセンス

MIT License
