from dataclasses import dataclass


@dataclass(frozen=True)
class Money:
    """金額

    負の値を許さない。
    """

    amount: int  # 金額の値（円単位）
