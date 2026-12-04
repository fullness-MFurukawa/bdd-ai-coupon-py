from dataclasses import dataclass

from coupon.domain.model.money import Money


@dataclass(frozen=True)
class CouponApplicationResult:
    """適用結果

    クーポンを使えないことは業務上の正常な結果であるため、例外ではなくこの型で返す。
    """

    successful: bool  # 成否
    error_message: str  # エラーメッセージ（成功時は空文字列）
    discount_amount: Money  # 割引額
    payment_amount: Money  # 支払金額
