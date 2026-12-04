from dataclasses import dataclass


@dataclass(frozen=True)
class CouponCode:
    """券種コード

    クーポンを識別する。
    """

    value: str  # 券種コードの値
