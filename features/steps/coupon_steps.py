from datetime import date, datetime

from behave import given, then, when
from behave.runner import Context

from coupon.domain.model.cart import Cart
from coupon.domain.model.coupon import Coupon
from coupon.domain.model.coupon_code import CouponCode
from coupon.domain.model.discount_rate import DiscountRate
from coupon.domain.model.expiration_date import ExpirationDate
from coupon.domain.model.membership_rank import MembershipRank
from coupon.domain.model.money import Money
from coupon.domain.model.point_rate import PointRate
from coupon.domain.model.points import Points


def prepare_cart(context: Context) -> Cart:
    """買い物かごを用意する

    Args:
        context: behave のコンテキスト

    Returns:
        シナリオの中で共有する買い物かご
    """
    cart: Cart | None = getattr(context, "cart", None)
    if cart is None:
        cart = Cart(context.total_amount, context.membership_rank)
        context.cart = cart
    return cart


def create_coupon(context: Context) -> Coupon:
    """クーポンを生成する

    Args:
        context: behave のコンテキスト

    Returns:
        背景で指定された内容のクーポン
    """
    return Coupon(
        context.coupon_code,
        context.minimum_purchase_amount,
        context.maximum_discount_amount,
        context.expiration_date,
    )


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
    # 切り捨ては DiscountRate.apply_to に固定しているため、何もしない
    pass


@given("ポイントは {points:d} ポイントを {yen:d} 円として計算する")
def point_rate_is(context: Context, points: int, yen: int) -> None:
    context.point_rate = PointRate(points, yen)


@given('現在日時は "{now}" である')
def current_date_time_is(context: Context, now: str) -> None:
    context.now = datetime.fromisoformat(now)


@given("ポイントを利用しない")
def points_are_not_used(context: Context) -> None:
    # ポイントを利用していない状態は買い物かごの初期状態であるため、何もしない
    pass


@given('会員ランクは "{membership_rank}" である')
def membership_rank_is(context: Context, membership_rank: str) -> None:
    context.membership_rank = MembershipRank.of(membership_rank)


@given("カートの購入金額は {total_amount:d} 円である")
def cart_total_amount_is(context: Context, total_amount: int) -> None:
    context.total_amount = Money(total_amount)


@given('クーポン "{coupon_code}" を適用済みである')
def coupon_is_applied(context: Context, coupon_code: str) -> None:
    context.result = context.discount_calculation_service.apply(
        create_coupon(context), prepare_cart(context), context.now
    )
    context.last_error_message = context.result.error_message
    assert context.result.successful is True, (
        f'前提のクーポンの適用に失敗しました: エラーメッセージ "{context.result.error_message}"'
    )


@given("ポイントを {points:d} ポイント利用する")
@when("ポイントを {points:d} ポイント利用する")
def use_points(context: Context, points: int) -> None:
    context.point_usage_result = context.discount_calculation_service.use_points(
        prepare_cart(context), Points(points), context.point_rate
    )
    context.last_error_message = context.point_usage_result.error_message


@when('クーポン "{coupon_code}" を適用する')
def apply_coupon(context: Context, coupon_code: str) -> None:
    context.result = context.discount_calculation_service.apply(
        create_coupon(context), prepare_cart(context), context.now
    )
    context.last_error_message = context.result.error_message


@when('クーポン "{coupon_code}" を解除する')
def cancel_coupon(context: Context, coupon_code: str) -> None:
    context.discount_calculation_service.cancel(prepare_cart(context))


@then("クーポンの適用は成功する")
def coupon_application_succeeds(context: Context) -> None:
    actual = context.result.successful
    assert actual is True, f"成否: 期待値 True、実際の値 {actual}"


@then("クーポンの適用は失敗する")
def coupon_application_fails(context: Context) -> None:
    actual = context.result.successful
    assert actual is False, f"成否: 期待値 False、実際の値 {actual}"


@then('エラーメッセージ "{error_message}" が表示される')
def error_message_is_shown(context: Context, error_message: str) -> None:
    actual = context.last_error_message
    assert actual == error_message, (
        f'エラーメッセージ: 期待値 "{error_message}"、実際の値 "{actual}"'
    )


@then("適用された割引率は {applied_discount_rate:d} パーセントである")
def applied_discount_rate_is(context: Context, applied_discount_rate: int) -> None:
    actual = context.result.applied_discount_rate
    assert actual == DiscountRate(applied_discount_rate), (
        f"適用された割引率: 期待値 {applied_discount_rate} %、実際の値 {actual.percent} %"
    )


@then("割引上限が適用される")
def maximum_discount_is_applied(context: Context) -> None:
    actual = context.result.maximum_discount_applied
    assert actual is True, f"割引上限が適用されたか: 期待値 True、実際の値 {actual}"


@then("ポイントの利用は解除される")
def point_usage_is_cancelled(context: Context) -> None:
    actual = context.result.point_usage_cancelled
    assert actual is True, f"ポイントの利用が解除されたか: 期待値 True、実際の値 {actual}"


@then("利用ポイントは {used_points:d} ポイントである")
def used_points_is(context: Context, used_points: int) -> None:
    actual = prepare_cart(context).used_points
    assert actual == Points(used_points), (
        f"利用ポイント: 期待値 {used_points} ポイント、実際の値 {actual.value} ポイント"
    )


@then("ポイントの利用は成功する")
def point_usage_succeeds(context: Context) -> None:
    actual = context.point_usage_result.successful
    assert actual is True, f"ポイントの利用の成否: 期待値 True、実際の値 {actual}"


@then("ポイントの利用は失敗する")
def point_usage_fails(context: Context) -> None:
    actual = context.point_usage_result.successful
    assert actual is False, f"ポイントの利用の成否: 期待値 False、実際の値 {actual}"


@given("ポイントによる値引き額は {point_discount_amount:d} 円である")
@then("ポイントによる値引き額は {point_discount_amount:d} 円である")
def point_discount_amount_is(context: Context, point_discount_amount: int) -> None:
    actual = prepare_cart(context).point_discount_amount
    assert actual == Money(point_discount_amount), (
        f"ポイントによる値引き額: 期待値 {point_discount_amount} 円、実際の値 {actual.amount} 円"
    )


@then("割引額は {discount_amount:d} 円である")
def discount_amount_is(context: Context, discount_amount: int) -> None:
    actual = prepare_cart(context).discount_amount
    assert actual == Money(discount_amount), (
        f"割引額: 期待値 {discount_amount} 円、実際の値 {actual.amount} 円"
    )


@given("支払金額は {payment_amount:d} 円である")
@then("支払金額は {payment_amount:d} 円である")
def payment_amount_is(context: Context, payment_amount: int) -> None:
    actual = prepare_cart(context).payment_amount
    assert actual == Money(payment_amount), (
        f"支払金額: 期待値 {payment_amount} 円、実際の値 {actual.amount} 円"
    )
