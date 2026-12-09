from datetime import date, datetime

from behave import given, then, when
from behave.runner import Context

from coupon.domain.model.cart import Cart
from coupon.domain.model.coupon import Coupon
from coupon.domain.model.coupon_code import CouponCode
from coupon.domain.model.expiration_date import ExpirationDate
from coupon.domain.model.membership_rank import MembershipRank
from coupon.domain.model.money import Money


@given('クーポン "{coupon_code}" が存在する')
def coupon_exists(context: Context, coupon_code: str) -> None:
    context.coupon_code = CouponCode(coupon_code)


@given('クーポン "{coupon_code}" の最低購入金額は {minimum_purchase_amount:d} 円である')
def coupon_has_minimum_purchase_amount(
    context: Context, coupon_code: str, minimum_purchase_amount: int
) -> None:
    context.minimum_purchase_amount = Money(minimum_purchase_amount)


@given('クーポン "{coupon_code}" の割引上限額は {maximum_discount_amount:d} 円である')
def coupon_has_maximum_discount_amount(
    context: Context, coupon_code: str, maximum_discount_amount: int
) -> None:
    context.maximum_discount_amount = Money(maximum_discount_amount)


@given('クーポン "{coupon_code}" の有効期限は "{expiration_date}" である')
def coupon_expires_on(context: Context, coupon_code: str, expiration_date: str) -> None:
    context.expiration_date = ExpirationDate(date.fromisoformat(expiration_date))


@given("割引額の端数は切り捨てる")
def discount_fraction_is_truncated(context: Context) -> None:
    # 今回の判定に関わらず、保持する値も無いため何もしない
    pass


@given("ポイントは {points:d} ポイントを {yen:d} 円として計算する")
def point_rate_is(context: Context, points: int, yen: int) -> None:
    context.point_rate_points = points
    context.point_rate_yen = yen


@given('現在日時は "{now}" である')
def current_date_time_is(context: Context, now: str) -> None:
    context.now = datetime.fromisoformat(now)


@given("ポイントを利用しない")
def points_are_not_used(context: Context) -> None:
    # 今回の判定に関わらず、保持する値も無いため何もしない
    pass


@given('会員ランクは "{membership_rank}" である')
def membership_rank_is(context: Context, membership_rank: str) -> None:
    context.membership_rank = MembershipRank.of(membership_rank)


@given("カートの購入金額は {total_amount:d} 円である")
def cart_total_amount_is(context: Context, total_amount: int) -> None:
    context.total_amount = Money(total_amount)


@when('クーポン "{coupon_code}" を適用する')
def apply_coupon(context: Context, coupon_code: str) -> None:
    coupon = Coupon(
        context.coupon_code,
        context.minimum_purchase_amount,
        context.maximum_discount_amount,
        context.expiration_date,
    )
    cart = Cart(context.total_amount, context.membership_rank)
    context.result = context.discount_calculation_service.apply(coupon, cart, context.now)


@then("クーポンの適用は失敗する")
def coupon_application_fails(context: Context) -> None:
    actual = context.result.successful
    assert actual is False, f"成否: 期待値 False、実際の値 {actual}"


@then('エラーメッセージ "{error_message}" が表示される')
def error_message_is_shown(context: Context, error_message: str) -> None:
    actual = context.result.error_message
    assert actual == error_message, (
        f'エラーメッセージ: 期待値 "{error_message}"、実際の値 "{actual}"'
    )


@then("割引額は {discount_amount:d} 円である")
def discount_amount_is(context: Context, discount_amount: int) -> None:
    actual = context.result.discount_amount
    assert actual == Money(discount_amount), (
        f"割引額: 期待値 {discount_amount} 円、実際の値 {actual.amount} 円"
    )


@then("支払金額は {payment_amount:d} 円である")
def payment_amount_is(context: Context, payment_amount: int) -> None:
    actual = context.result.payment_amount
    assert actual == Money(payment_amount), (
        f"支払金額: 期待値 {payment_amount} 円、実際の値 {actual.amount} 円"
    )
