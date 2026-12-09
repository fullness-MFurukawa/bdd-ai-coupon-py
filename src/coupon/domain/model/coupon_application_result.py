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

    @classmethod
    def failure(cls, error_message: str, payment_amount: Money) -> "CouponApplicationResult":
        """適用の失敗

        Args:
            error_message: エラーメッセージ
            payment_amount: 購入金額。割引されないため、そのまま支払金額となる

        Returns:
            成否が False、割引額が 0 円の適用結果
        """
        return cls(
            successful=False,
            error_message=error_message,
            discount_amount=Money(0),
            payment_amount=payment_amount,
        )
