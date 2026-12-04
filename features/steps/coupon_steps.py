from behave import given, then, when
from behave.api.pending_step import StepNotImplementedError
from behave.runner import Context


@given('クーポン "{coupon_code}" が存在する')
def coupon_exists(context: Context, coupon_code: str) -> None:
    raise StepNotImplementedError()


@given('クーポン "{coupon_code}" の最低購入金額は {minimum_purchase_amount:d} 円である')
def coupon_has_minimum_purchase_amount(
    context: Context, coupon_code: str, minimum_purchase_amount: int
) -> None:
    raise StepNotImplementedError()


@given('クーポン "{coupon_code}" の割引上限額は {maximum_discount_amount:d} 円である')
def coupon_has_maximum_discount_amount(
    context: Context, coupon_code: str, maximum_discount_amount: int
) -> None:
    raise StepNotImplementedError()


@given('クーポン "{coupon_code}" の有効期限は "{expiration_date}" である')
def coupon_expires_on(context: Context, coupon_code: str, expiration_date: str) -> None:
    raise StepNotImplementedError()


@given("割引額の端数は切り捨てる")
def discount_fraction_is_truncated(context: Context) -> None:
    raise StepNotImplementedError()


@given("ポイントは {points:d} ポイントを {yen:d} 円として計算する")
def point_rate_is(context: Context, points: int, yen: int) -> None:
    raise StepNotImplementedError()


@given('現在日時は "{now}" である')
def current_date_time_is(context: Context, now: str) -> None:
    raise StepNotImplementedError()


@given("ポイントを利用しない")
def points_are_not_used(context: Context) -> None:
    raise StepNotImplementedError()


@given('会員ランクは "{membership_rank}" である')
def membership_rank_is(context: Context, membership_rank: str) -> None:
    raise StepNotImplementedError()


@given("カートの購入金額は {total_amount:d} 円である")
def cart_total_amount_is(context: Context, total_amount: int) -> None:
    raise StepNotImplementedError()


@when('クーポン "{coupon_code}" を適用する')
def apply_coupon(context: Context, coupon_code: str) -> None:
    raise StepNotImplementedError()


@then("クーポンの適用は失敗する")
def coupon_application_fails(context: Context) -> None:
    raise StepNotImplementedError()


@then('エラーメッセージ "{error_message}" が表示される')
def error_message_is_shown(context: Context, error_message: str) -> None:
    raise StepNotImplementedError()


@then("割引額は {discount_amount:d} 円である")
def discount_amount_is(context: Context, discount_amount: int) -> None:
    raise StepNotImplementedError()


@then("支払金額は {payment_amount:d} 円である")
def payment_amount_is(context: Context, payment_amount: int) -> None:
    raise StepNotImplementedError()
