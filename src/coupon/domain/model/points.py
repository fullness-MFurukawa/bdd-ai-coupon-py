from dataclasses import dataclass

from coupon.domain.error.domain_error import DomainError


@dataclass(frozen=True)
class Points:
    """ポイント数

    負の値を許さない。
    """

    value: int  # ポイント数の値

    def __post_init__(self) -> None:
        if self.value < 0:
            raise DomainError(f"ポイント数に負の値は指定できません: {self.value}")
