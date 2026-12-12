from dataclasses import dataclass

from coupon.domain.model.discount_rate import DiscountRate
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
    applied_discount_rate: DiscountRate  # 適用された割引率（失敗時は 0%）
    maximum_discount_applied: bool  # 割引上限が適用されたか
    point_usage_cancelled: bool  # ポイントの利用が解除されたか

    @classmethod
    def success(
        cls,
        discount_amount: Money,
        payment_amount: Money,
        applied_discount_rate: DiscountRate,
        maximum_discount_applied: bool,
        point_usage_cancelled: bool,
    ) -> "CouponApplicationResult":
        """適用の成功

        Args:
            discount_amount: 割引額
            payment_amount: 支払金額
            applied_discount_rate: 適用された割引率
            maximum_discount_applied: 割引上限が適用されたか
            point_usage_cancelled: ポイントの利用が解除されたか

        Returns:
            成否が True、エラーメッセージが空文字列の適用結果
        """
        return cls(
            successful=True,
            error_message="",
            discount_amount=discount_amount,
            payment_amount=payment_amount,
            applied_discount_rate=applied_discount_rate,
            maximum_discount_applied=maximum_discount_applied,
            point_usage_cancelled=point_usage_cancelled,
        )

    @classmethod
    def failure(cls, error_message: str, payment_amount: Money) -> "CouponApplicationResult":
        """適用の失敗

        Args:
            error_message: エラーメッセージ
            payment_amount: 買い物かごの支払金額。適用が失敗しても買い物かごは変わらない

        Returns:
            成否が False、割引額が 0 円、適用された割引率が 0% の適用結果
        """
        # 割引していないため、適用された割引率は 0% とする
        return cls(
            successful=False,
            error_message=error_message,
            discount_amount=Money(0),
            payment_amount=payment_amount,
            applied_discount_rate=DiscountRate(0),
            maximum_discount_applied=False,
            point_usage_cancelled=False,
        )
