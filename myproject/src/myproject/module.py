"""
myproject.module
================
pytest 学習用サンプルモジュール。

以下のテスト手法に対応したコードを提供します:
  - 基本アサーション (assert)
  - 例外テスト (pytest.raises)
  - パラメータ化 (pytest.mark.parametrize)
  - フィクスチャ (pytest.fixture)
  - モック/スタブ (monkeypatch, unittest.mock)
  - 標準出力キャプチャ (capsys)
  - 一時ファイル (tmp_path)
  - 警告キャプチャ (recwarn / pytest.warns)
  - カスタムマーク (pytest.mark)
  - 浮動小数点比較 (pytest.approx)
"""

from __future__ import annotations

import json
import os
import warnings
from pathlib import Path
from typing import Any

import requests


# ---------------------------------------------------------------------------
# 基本的な数値演算関数
# 対象テスト: 基本アサーション / pytest.approx / pytest.mark.parametrize
# ---------------------------------------------------------------------------


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    """ゼロ除算時に ValueError を送出する。"""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def celsius_to_fahrenheit(celsius: float) -> float:
    """浮動小数点を含む変換 — pytest.approx での比較を想定。"""
    return celsius * 9 / 5 + 32


def clamp(value: float, min_val: float, max_val: float) -> float:
    """value を [min_val, max_val] の範囲に収める。"""
    return max(min_val, min(max_val, value))


# ---------------------------------------------------------------------------
# 整数演算・再帰
# 対象テスト: 例外テスト / pytest.mark.parametrize
# ---------------------------------------------------------------------------


def factorial(n: int) -> int:
    """n! を返す。n < 0 のとき ValueError を送出する。"""
    if not isinstance(n, int):
        raise TypeError(f"Expected int, got {type(n).__name__}")
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n == 0:
        return 1
    return n * factorial(n - 1)


def is_prime(n: int) -> bool:
    """n が素数であれば True を返す。"""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True


# ---------------------------------------------------------------------------
# 文字列関数
# 対象テスト: 基本アサーション / pytest.mark.parametrize
# ---------------------------------------------------------------------------


def is_palindrome(s: str) -> bool:
    """文字列が回文かどうかを判定する（大文字小文字・空白を無視）。"""
    normalized = s.lower().replace(" ", "")
    return normalized == normalized[::-1]


def format_greeting(name: str, language: str = "en") -> str:
    """指定言語で挨拶文を返す。未対応言語は ValueError を送出する。"""
    greetings: dict[str, str] = {
        "en": f"Hello, {name}!",
        "ja": f"こんにちは、{name}！",
        "es": f"¡Hola, {name}!",
        "fr": f"Bonjour, {name}!",
    }
    if language not in greetings:
        raise ValueError(f"Unsupported language: {language!r}")
    return greetings[language]


def process_text(text: str) -> dict[str, int]:
    """テキストの単語数・文字数・ユニーク単語数を返す。"""
    words = text.split()
    return {
        "word_count": len(words),
        "char_count": len(text),
        "unique_words": len({w.lower() for w in words}),
    }


# ---------------------------------------------------------------------------
# コレクション操作
# 対象テスト: 基本アサーション / pytest.mark.parametrize
# ---------------------------------------------------------------------------


def filter_even(numbers: list[int]) -> list[int]:
    """偶数のみを抽出したリストを返す。"""
    return [n for n in numbers if n % 2 == 0]


def flatten(nested: list[Any]) -> list[Any]:
    """ネストされたリストを1次元に平坦化する。"""
    result: list[Any] = []
    for item in nested:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result


def find_max(numbers: list[float]) -> float:
    """リストの最大値を返す。空リストは ValueError を送出する。"""
    if not numbers:
        raise ValueError("Cannot find max of empty list")
    return max(numbers)


def group_by_parity(numbers: list[int]) -> dict[str, list[int]]:
    """数値リストを偶数・奇数に分類する。"""
    return {
        "even": [n for n in numbers if n % 2 == 0],
        "odd": [n for n in numbers if n % 2 != 0],
    }


# ---------------------------------------------------------------------------
# クラス
# 対象テスト: フィクスチャ / クラスベーステスト / 例外テスト
# ---------------------------------------------------------------------------


class BankAccount:
    """シンプルな銀行口座クラス。フィクスチャやクラスベーステストに適している。"""

    def __init__(self, owner: str, initial_balance: float = 0.0) -> None:
        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative")
        self.owner = owner
        self._balance = initial_balance
        self._transactions: list[dict[str, Any]] = []

    @property
    def balance(self) -> float:
        return self._balance

    def deposit(self, amount: float) -> float:
        """入金する。amount <= 0 は ValueError を送出する。"""
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self._balance += amount
        self._transactions.append({"type": "deposit", "amount": amount})
        return self._balance

    def withdraw(self, amount: float) -> float:
        """出金する。残高不足・非正の金額は ValueError を送出する。"""
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount
        self._transactions.append({"type": "withdrawal", "amount": amount})
        return self._balance

    def get_transaction_history(self) -> list[dict[str, Any]]:
        return list(self._transactions)

    def __repr__(self) -> str:
        return f"BankAccount(owner={self.owner!r}, balance={self._balance})"


class Calculator:
    """四則演算と履歴を持つ電卓クラス。"""

    OPERATORS = {"+", "-", "*", "/"}

    def __init__(self) -> None:
        self.history: list[str] = []

    def calculate(self, a: float, operator: str, b: float) -> float:
        """演算子を受け取り計算結果を返す。不正な演算子は ValueError を送出する。"""
        if operator not in self.OPERATORS:
            raise ValueError(f"Unknown operator: {operator!r}")
        if operator == "/" and b == 0:
            raise ZeroDivisionError("Division by zero")

        ops = {
            "+": lambda x, y: x + y,
            "-": lambda x, y: x - y,
            "*": lambda x, y: x * y,
            "/": lambda x, y: x / y,
        }
        result = ops[operator](a, b)
        self.history.append(f"{a} {operator} {b} = {result}")
        return result

    def clear_history(self) -> None:
        self.history.clear()


class Stack:
    """LIFO スタック。空のスタックへの操作は IndexError を送出する。"""

    def __init__(self) -> None:
        self._items: list[Any] = []

    def push(self, item: Any) -> None:
        self._items.append(item)

    def pop(self) -> Any:
        if self.is_empty():
            raise IndexError("Pop from empty stack")
        return self._items.pop()

    def peek(self) -> Any:
        if self.is_empty():
            raise IndexError("Peek at empty stack")
        return self._items[-1]

    def is_empty(self) -> bool:
        return len(self._items) == 0

    def size(self) -> int:
        return len(self._items)


class UserService:
    """外部 API を使ったユーザー操作サービス。monkeypatch / mock に適している。"""

    BASE_URL = "https://jsonplaceholder.typicode.com"

    def get_user(self, user_id: int) -> dict[str, Any]:
        response = requests.get(f"{self.BASE_URL}/users/{user_id}", timeout=5)
        response.raise_for_status()
        return response.json()

    def create_post(self, title: str, body: str, user_id: int) -> dict[str, Any]:
        response = requests.post(
            f"{self.BASE_URL}/posts",
            json={"title": title, "body": body, "userId": user_id},
            timeout=5,
        )
        response.raise_for_status()
        return response.json()


# ---------------------------------------------------------------------------
# 外部依存を持つ関数
# 対象テスト: monkeypatch / unittest.mock
# ---------------------------------------------------------------------------


def fetch_user_data(user_id: int) -> dict[str, Any]:
    """外部 API からユーザー情報を取得する（モックに適している）。"""
    response = requests.get(
        f"https://jsonplaceholder.typicode.com/users/{user_id}", timeout=5
    )
    response.raise_for_status()
    return response.json()


def get_current_user() -> str:
    """環境変数 APP_USER からユーザー名を取得する。未設定なら 'anonymous'。"""
    return os.environ.get("APP_USER", "anonymous")


def send_notification(message: str, recipient: str) -> bool:
    """外部サービスへ通知を送信する（monkeypatch でスタブ化を想定）。"""
    response = requests.post(
        "https://notifications.example.com/send",
        json={"message": message, "recipient": recipient},
        timeout=5,
    )
    return response.status_code == 200


def get_app_config() -> dict[str, Any]:
    """複数の環境変数からアプリ設定を組み立てる。"""
    return {
        "debug": os.environ.get("APP_DEBUG", "false").lower() == "true",
        "host": os.environ.get("APP_HOST", "localhost"),
        "port": int(os.environ.get("APP_PORT", "8080")),
        "user": os.environ.get("APP_USER", "anonymous"),
    }


# ---------------------------------------------------------------------------
# ファイル I/O 関数
# 対象テスト: tmp_path フィクスチャ
# ---------------------------------------------------------------------------


def write_config(filepath: Path, config: dict[str, Any]) -> None:
    """設定を JSON ファイルに書き込む。"""
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(config, f, indent=2, ensure_ascii=False)


def read_config(filepath: Path) -> dict[str, Any]:
    """JSON 設定ファイルを読み込む。ファイルが存在しない場合は FileNotFoundError。"""
    if not filepath.exists():
        raise FileNotFoundError(f"Config file not found: {filepath}")
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


def count_lines(filepath: Path) -> int:
    """テキストファイルの行数を返す。"""
    if not filepath.exists():
        raise FileNotFoundError(f"File not found: {filepath}")
    with open(filepath, "r", encoding="utf-8") as f:
        return sum(1 for _ in f)


def append_to_log(filepath: Path, message: str) -> None:
    """ログファイルにメッセージを追記する。"""
    with open(filepath, "a", encoding="utf-8") as f:
        f.write(message + "\n")


# ---------------------------------------------------------------------------
# 標準出力を伴う関数
# 対象テスト: capsys / capfd
# ---------------------------------------------------------------------------


def print_report(data: dict[str, Any]) -> None:
    """辞書の内容を整形して標準出力に表示する。"""
    print("=== Report ===")
    for key, value in data.items():
        print(f"  {key}: {value}")
    print("==============")


def print_table(headers: list[str], rows: list[list[Any]]) -> None:
    """ヘッダーと行データを表形式で標準出力に表示する。"""
    widths = [
        max(len(str(h)), max((len(str(r[i])) for r in rows), default=0))
        for i, h in enumerate(headers)
    ]
    header_line = " | ".join(str(h).ljust(w) for h, w in zip(headers, widths))
    print(header_line)
    print("-" * len(header_line))
    for row in rows:
        print(" | ".join(str(cell).ljust(w) for cell, w in zip(row, widths)))


# ---------------------------------------------------------------------------
# 警告を発する関数
# 対象テスト: pytest.warns / recwarn
# ---------------------------------------------------------------------------


def safe_sqrt(value: float) -> float:
    """平方根を返す。負の値は UserWarning を出して 0 を返す。"""
    if value < 0:
        warnings.warn(
            f"safe_sqrt received negative value ({value}), returning 0",
            UserWarning,
            stacklevel=2,
        )
        return 0.0
    return value**0.5


def deprecated_add(a: float, b: float) -> float:
    """add() の非推奨エイリアス。DeprecationWarning を送出する。"""
    warnings.warn(
        "deprecated_add() is deprecated, use add() instead",
        DeprecationWarning,
        stacklevel=2,
    )
    return add(a, b)


# ---------------------------------------------------------------------------
# 低速・統合テスト用
# 対象テスト: pytest.mark.slow / pytest.mark.integration / pytest.mark.skip
# ---------------------------------------------------------------------------


def slow_computation(n: int) -> int:
    """大きな計算を模した低速関数（@pytest.mark.slow 対象）。"""
    import time

    time.sleep(0.1)
    return sum(range(n))


def get_remote_status() -> str:
    """外部サービスの稼働状況を確認する（@pytest.mark.integration 対象）。"""
    response = requests.get("https://jsonplaceholder.typicode.com/todos/1", timeout=5)
    return "ok" if response.status_code == 200 else "error"
