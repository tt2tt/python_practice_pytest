"""
myproject.main
==============
アプリケーションのエントリーポイント。
"""

from __future__ import annotations

from myproject.module import (
    BankAccount,
    Calculator,
    format_greeting,
    get_app_config,
    print_report,
)


def run_demo() -> None:
    config = get_app_config()
    print_report(config)

    calc = Calculator()
    results = [
        calc.calculate(10, "+", 5),
        calc.calculate(10, "-", 3),
        calc.calculate(4, "*", 7),
        calc.calculate(20, "/", 4),
    ]
    print("Calculator results:", results)
    print("History:", calc.history)

    account = BankAccount(owner=config["user"], initial_balance=1000.0)
    account.deposit(500.0)
    account.withdraw(200.0)
    print(f"Balance for {account.owner}: {account.balance}")

    greeting = format_greeting(config["user"], language="en")
    print(greeting)


def main() -> None:
    run_demo()


if __name__ == "__main__":
    main()
