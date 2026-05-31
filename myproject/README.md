# myproject — pytest 学習用サンプル

## セットアップ

```bash
# 仮想環境を作成・有効化
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

# パッケージと開発用依存関係をインストール
pip install -e ".[dev]"
```

## テストの実行

```bash
# すべてのテストを実行
pytest

# カバレッジレポート付きで実行
pytest --cov

# 特定のマークだけ実行（例: slow を除外）
pytest -m "not slow"

# 特定のマークだけ実行
pytest -m unit

# テスト名でフィルタ
pytest -k "palindrome"

# 失敗したテストのみ再実行
pytest --lf

# 詳細出力
pytest -v
```

## ディレクトリ構成

```
myproject/
├── src/
│   └── myproject/
│       ├── __init__.py      # パッケージ公開 API
│       ├── main.py          # エントリーポイント
│       └── module.py        # テスト対象の関数・クラス群
├── tests/
│   ├── __init__.py
│   └── test_module.py       # テストを記述するファイル
├── docs/
├── pyproject.toml           # プロジェクト設定・pytest 設定
├── README.md
├── .gitignore
└── LICENSE
```

## テスト対象の主な機能

| 関数 / クラス | カバーする pytest 機能 |
|---|---|
| `add`, `subtract`, `multiply`, `divide` | 基本アサーション、`pytest.approx` |
| `divide`, `factorial`, `find_max` | `pytest.raises` |
| `is_palindrome`, `format_greeting`, `filter_even` | `pytest.mark.parametrize` |
| `BankAccount`, `Calculator`, `Stack` | `@pytest.fixture`、クラスベーステスト |
| `fetch_user_data`, `send_notification` | `monkeypatch` / `unittest.mock` |
| `get_current_user`, `get_app_config` | `monkeypatch.setenv` |
| `write_config`, `read_config`, `count_lines` | `tmp_path` |
| `print_report`, `print_table` | `capsys` |
| `safe_sqrt`, `deprecated_add` | `pytest.warns` |
| `slow_computation`, `get_remote_status` | `@pytest.mark.slow`, `@pytest.mark.integration` |
