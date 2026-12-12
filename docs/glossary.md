# 対訳表

ユビキタス言語（日本語）と、Python の実装名の対応を定めます。クラス名・属性名・メソッド名は、
この表に従って記述します。表に無い用語が必要になった場合は、名前を定める前に確認してください。

対象は、`features/coupon.feature` のすべてのシナリオに必要な範囲です。
シナリオを追加するたびに、この表も更新します。

| ユビキタス言語 | 分類 | クラス | 属性・メソッド | 備考 |
|---|---|---|---|---|
| 金額 | 値オブジェクト | `Money` | | 負の値を許さない。`@dataclass(frozen=True)`。コンストラクタの引数の名前は `amount` |
| 会員ランク | 値オブジェクト | `MembershipRank` | `of(str)` | `Enum` とし、一般 `GENERAL`・ゴールド `GOLD`・プラチナ `PLATINUM` の3つのメンバーを持つ。メンバーの値は日本語の名称。`of` は日本語の名称からメンバーを得るクラスメソッドで、引数の名前は `display_name` |
| 有効期限 | 値オブジェクト | `ExpirationDate` | | 当日まで有効。`@dataclass(frozen=True)`。コンストラクタの引数の名前は `date` |
| 券種コード | 値オブジェクト | `CouponCode` | | クーポンを識別する。`@dataclass(frozen=True)`。コンストラクタの引数の名前は `value` |
| 適用結果 | 値オブジェクト | `CouponApplicationResult` | | 成否・エラーメッセージ・割引額・支払金額・適用された割引率・割引上限が適用されたか・ポイントの利用が解除されたか。`@dataclass(frozen=True)`。コンストラクタの引数は `successful`、`error_message`、`discount_amount`、`payment_amount`、`applied_discount_rate`、`maximum_discount_applied`、`point_usage_cancelled` の順 |
| クーポン | エンティティ | `Coupon` | `__eq__`、`__hash__` | 識別子は券種コード。同一性は券種コードで判定する。コンストラクタの引数の名前は `coupon_code`、`minimum_purchase_amount`、`maximum_discount_amount`、`expiration_date` |
| 買い物かご | エンティティ | `Cart` | | コンストラクタの引数の名前は `total_amount`、`membership_rank`。クーポンの適用とポイントの利用状態を持つ。生成した時点では、クーポンを適用せず、ポイントを利用していない |
| 割引計算 | ドメインサービス | `DiscountCalculationService` | | |
| クーポンを適用する | メソッド | `DiscountCalculationService` | `apply(Coupon, Cart, datetime)` | 戻り値は `CouponApplicationResult`、引数の名前は `coupon`、`cart`、`now`、ステップ定義はこれを呼び出す。判定は有効期限、最低購入金額の順に行い、両方を満たさない場合は有効期限切れのメッセージを返す。適用できない場合は買い物かごの状態を変更せず、`CouponApplicationResult.failure` を返す。適用できる場合は `calculate_discount` で割引額を求めてから `Cart.apply_coupon` を呼び出し、`CouponApplicationResult.success` を返す |
| クーポンが使えるか | メソッド | `DiscountCalculationService` | `can_apply(Coupon, Cart, datetime)` | 戻り値は `bool`、引数の名前は `coupon`、`cart`、`now` |
| 業務ルール違反 | 例外 | `DomainError` | `__init__(str)` | `Exception` を継承、値オブジェクトやエンティティの制約に反する値を渡された場合に送出する。引数の名前は `message`。原因となる例外を包む場合は `raise … from` を使用する |
| 金額が他の金額より少ないか | メソッド | `Money` | `is_less_than(Money)` | 戻り値は `bool`、引数の名前は `other` |
| 指定した日が有効期限内か | メソッド | `ExpirationDate` | `is_valid_on(datetime.date)` | 当日まで有効。引数の日付が有効期限の日付以前であれば `True`。引数の名前は `target_date` |
| 最低購入金額を満たすか | メソッド | `Coupon` | `is_satisfied_by(Money)` | 引数は購入金額で、名前は `total_amount`。購入金額が最低購入金額以上であれば `True` |
| クーポンが有効期限内か | メソッド | `Coupon` | `is_valid_on(datetime)` | 引数の名前は `now`。日時を日付に変換し、`ExpirationDate.is_valid_on` に委譲する |
| 適用の失敗 | メソッド | `CouponApplicationResult` | `failure(str, Money)` | クラスメソッド。引数はエラーメッセージと支払金額で、名前は `error_message`、`payment_amount`。支払金額には、変更されない買い物かごの支払金額を渡す。成否は `False`、割引額は 0 円、適用された割引率は 0%（`DiscountRate(0)`）、割引上限が適用されたかとポイントの利用が解除されたかは `False` とする |
| 最低購入金額未満のエラーメッセージ | 文言 | `DiscountCalculationService` | | 「{最低購入金額} 円以上のお買い上げでご利用いただけます」。金額は最低購入金額から生成し、3桁ごとにカンマで区切る（書式指定の `,` を使用する） |
| 有効期限切れのエラーメッセージ | 文言 | `DiscountCalculationService` | | 「このクーポンは有効期限が切れています」 |
| 券種コード | 属性 | `Coupon` | `coupon_code` | 型は `CouponCode`。読み取り専用の `property` |
| 最低購入金額 | 属性 | `Coupon` | `minimum_purchase_amount` | 型は `Money`。読み取り専用の `property` |
| 割引上限額 | 属性 | `Coupon` | `maximum_discount_amount` | 型は `Money`。読み取り専用の `property` |
| 有効期限 | 属性 | `Coupon` | `expiration_date` | 型は `ExpirationDate`。読み取り専用の `property` |
| 購入金額 | 属性 | `Cart` | `total_amount` | 型は `Money`。読み取り専用の `property` |
| 会員ランク | 属性 | `Cart` | `membership_rank` | 型は `MembershipRank`。読み取り専用の `property` |
| 会員ランクの名称 | 属性 | `MembershipRank` | `display_name` | 型は `str`（一般・ゴールド・プラチナ）。メンバーの値を返す `property`。`of` はこの値で探索する |
| 成否 | 属性 | `CouponApplicationResult` | `successful` | 型は `bool` |
| エラーメッセージ | 属性 | `CouponApplicationResult` | `error_message` | 型は `str`（成功時は空文字列） |
| 割引額 | 属性 | `CouponApplicationResult` | `discount_amount` | 型は `Money` |
| 支払金額 | 属性 | `CouponApplicationResult` | `payment_amount` | 型は `Money` |
| 金額の値 | 属性 | `Money` | `amount` | 型は `int`（円単位） |
| 券種コードの値 | 属性 | `CouponCode` | `value` | 型は `str` |
| 有効期限の日付 | 属性 | `ExpirationDate` | `date` | 型は `datetime.date` |
| 割引率 | 値オブジェクト | `DiscountRate` | | `@dataclass(frozen=True)`。属性は `percent: int`（パーセント）。0〜100 の範囲外は `DomainError` |
| 割引率を適用する | メソッド | `DiscountRate` | `apply_to(Money)` | 戻り値は `Money`、引数の名前は `amount`。金額に割引率を掛けて 1 円未満を切り捨てる |
| 割引率 | 属性 | `MembershipRank` | `discount_rate` | 型は `DiscountRate`。`property`。一般 5%・ゴールド 10%・プラチナ 15% |
| ポイント数 | 値オブジェクト | `Points` | | `@dataclass(frozen=True)`。属性は `value: int`。負の値は `DomainError` |
| ポイントの換算率 | 値オブジェクト | `PointRate` | | `@dataclass(frozen=True)`。属性は `points: int`、`yen: int`（`points` ポイントを `yen` 円とする）。`points` は 1 以上、`yen` は 0 以上で、それ以外は `DomainError` |
| ポイントを金額に換算する | メソッド | `PointRate` | `to_money(Points)` | 戻り値は `Money`、引数の名前は `points`。1 円未満は切り捨てる |
| 金額を差し引く | メソッド | `Money` | `subtract(Money)` | 戻り値は `Money`、引数の名前は `other`。結果が負になる場合は `DomainError` |
| 適用中のクーポン | 属性 | `Cart` | `applied_coupon` | 型は `Coupon \| None`。読み取り専用の `property` |
| 割引額 | 属性 | `Cart` | `discount_amount` | 型は `Money`。初期値は 0 円。読み取り専用の `property` |
| 利用ポイント | 属性 | `Cart` | `used_points` | 型は `Points`。初期値は 0 ポイント。読み取り専用の `property` |
| ポイントによる値引き額 | 属性 | `Cart` | `point_discount_amount` | 型は `Money`。初期値は 0 円。読み取り専用の `property` |
| 支払金額 | 属性 | `Cart` | `payment_amount` | 型は `Money`。購入金額から割引額とポイントによる値引き額を差し引いた金額。読み取り専用の `property` |
| クーポンを適用中か | メソッド | `Cart` | `is_coupon_applied()` | 戻り値は `bool` |
| ポイントを利用中か | メソッド | `Cart` | `is_using_points()` | 戻り値は `bool` |
| クーポンを適用する | メソッド | `Cart` | `apply_coupon(Coupon, Money)` | 引数の名前は `coupon`、`discount_amount`。ポイントの利用を解除する |
| クーポンを解除する | メソッド | `Cart` | `cancel_coupon()` | クーポンを適用していない場合は `DomainError` |
| ポイントを利用する | メソッド | `Cart` | `use_points(Points, Money)` | 引数の名前は `points`、`point_discount_amount`。ポイントによる値引き額が購入金額を超える場合は `DomainError`。クーポンの適用中に呼び出された場合も、プログラムの誤りとして `DomainError`（併用できるかの判断は `DiscountCalculationService.use_points` が行い、`PointUsageResult.failure` を返す。`Cart` の確認は、ドメインサービスを通さずに呼び出された場合でも、クーポンとポイントが併用された状態にならないようにするためのもの） |
| 割引額を計算する | メソッド | `DiscountCalculationService` | `calculate_discount(Coupon, Cart)` | 引数の名前は `coupon`、`cart`。会員ランクの割引率を購入金額に適用し、その結果が割引上限額を超える場合は割引上限額とする。戻り値は `tuple[Money, bool]` で、割引額と、割引上限が適用されたかの順 |
| クーポンを解除する | メソッド | `DiscountCalculationService` | `cancel(Cart)` | 戻り値は `None`、引数の名前は `cart`。`Cart.cancel_coupon` に委譲する |
| ポイントを利用する | メソッド | `DiscountCalculationService` | `use_points(Cart, Points, PointRate)` | 戻り値は `PointUsageResult`、引数の名前は `cart`、`points`、`point_rate`。クーポンの適用中は買い物かごの状態を変更せず、`PointUsageResult.failure` を返す |
| 併用不可のエラーメッセージ | 文言 | `DiscountCalculationService` | | 「クーポンとポイントは併用できません」 |
| 適用の成功 | メソッド | `CouponApplicationResult` | `success(Money, Money, DiscountRate, bool, bool)` | クラスメソッド。引数の名前は `discount_amount`、`payment_amount`、`applied_discount_rate`、`maximum_discount_applied`、`point_usage_cancelled`。成否は `True`、エラーメッセージは空文字列とする |
| 適用された割引率 | 属性 | `CouponApplicationResult` | `applied_discount_rate` | 型は `DiscountRate`。適用が失敗した場合は 0% |
| 割引上限が適用されたか | 属性 | `CouponApplicationResult` | `maximum_discount_applied` | 型は `bool`。切り捨て後の割引額が割引上限額を超える場合だけ `True` |
| ポイントの利用が解除されたか | 属性 | `CouponApplicationResult` | `point_usage_cancelled` | 型は `bool` |
| ポイントの利用結果 | 値オブジェクト | `PointUsageResult` | | 成否・エラーメッセージ。`@dataclass(frozen=True)`。コンストラクタの引数は `successful`、`error_message` の順 |
| ポイント利用の成功 | メソッド | `PointUsageResult` | `success()` | クラスメソッド。成否は `True`、エラーメッセージは空文字列とする |
| ポイント利用の失敗 | メソッド | `PointUsageResult` | `failure(str)` | クラスメソッド。引数の名前は `error_message`。成否は `False` とする |
| 成否 | 属性 | `PointUsageResult` | `successful` | 型は `bool` |
| エラーメッセージ | 属性 | `PointUsageResult` | `error_message` | 型は `str`（成功時は空文字列） |
| ポイント数の値 | 属性 | `Points` | `value` | 型は `int` |
| 割引率の値 | 属性 | `DiscountRate` | `percent` | 型は `int`（パーセント） |
| ポイントの換算率のポイント数 | 属性 | `PointRate` | `points` | 型は `int` |
| ポイントの換算率の金額 | 属性 | `PointRate` | `yen` | 型は `int`（円単位） |

値オブジェクトの属性は `dataclass` のフィールドとして宣言し、エンティティの属性は `_` で始まる非公開の属性に保持して
読み取り専用の `property` で公開します。

## ステップ定義

ステップ定義は、`features/steps/coupon_steps.py` に記述し、`behave` の `@given`、`@when`、`@then` で登録します。
ステップ文は behave の既定である `parse` 形式のパターンで記述し、`{coupon_code}` は文字列を、`{amount:d}` は整数を
その名前の引数として受け取ります。関数は第1引数に `context` を受け取り、ステップ文と関数名は次の表に従います。

| 種別 | ステップ文 | 関数名 | 引数 |
|---|---|---|---|
| 前提 | クーポン "{coupon_code}" が存在する | `coupon_exists` | `coupon_code: str` |
| 前提 | クーポン "{coupon_code}" の最低購入金額は {minimum_purchase_amount:d} 円である | `coupon_has_minimum_purchase_amount` | `coupon_code: str`、`minimum_purchase_amount: int` |
| 前提 | クーポン "{coupon_code}" の割引上限額は {maximum_discount_amount:d} 円である | `coupon_has_maximum_discount_amount` | `coupon_code: str`、`maximum_discount_amount: int` |
| 前提 | クーポン "{coupon_code}" の有効期限は "{expiration_date}" である | `coupon_expires_on` | `coupon_code: str`、`expiration_date: str` |
| 前提 | 割引額の端数は切り捨てる | `discount_fraction_is_truncated` | なし |
| 前提 | ポイントは {points:d} ポイントを {yen:d} 円として計算する | `point_rate_is` | `points: int`、`yen: int` |
| 前提 | 現在日時は "{now}" である | `current_date_time_is` | `now: str` |
| 前提 | ポイントを利用しない | `points_are_not_used` | なし |
| 前提 | 会員ランクは "{membership_rank}" である | `membership_rank_is` | `membership_rank: str` |
| 前提 | カートの購入金額は {total_amount:d} 円である | `cart_total_amount_is` | `total_amount: int` |
| もし | クーポン "{coupon_code}" を適用する | `apply_coupon` | `coupon_code: str` |
| ならば | クーポンの適用は失敗する | `coupon_application_fails` | なし |
| ならば | エラーメッセージ "{error_message}" が表示される | `error_message_is_shown` | `error_message: str` |
| ならば | 割引額は {discount_amount:d} 円である | `discount_amount_is` | `discount_amount: int` |
| 前提・ならば | 支払金額は {payment_amount:d} 円である | `payment_amount_is` | `payment_amount: int` |
| 前提・もし | ポイントを {points:d} ポイント利用する | `use_points` | `points: int` |
| 前提・ならば | ポイントによる値引き額は {point_discount_amount:d} 円である | `point_discount_amount_is` | `point_discount_amount: int` |
| 前提 | クーポン "{coupon_code}" を適用済みである | `coupon_is_applied` | `coupon_code: str` |
| もし | クーポン "{coupon_code}" を解除する | `cancel_coupon` | `coupon_code: str` |
| ならば | クーポンの適用は成功する | `coupon_application_succeeds` | なし |
| ならば | 適用された割引率は {applied_discount_rate:d} パーセントである | `applied_discount_rate_is` | `applied_discount_rate: int` |
| ならば | 割引上限が適用される | `maximum_discount_is_applied` | なし |
| ならば | ポイントの利用は解除される | `point_usage_is_cancelled` | なし |
| ならば | 利用ポイントは {used_points:d} ポイントである | `used_points_is` | `used_points: int` |
| ならば | ポイントの利用は成功する | `point_usage_succeeds` | なし |
| ならば | ポイントの利用は失敗する | `point_usage_fails` | なし |

関数名は、前提では状況を表す名前（`coupon_exists` など）、もしでは動詞から始まる名前（`apply_coupon`）、
ならばでは検証する内容を表す名前（`coupon_application_fails` など）とします。

種別が「前提・もし」「前提・ならば」の行は、1つの関数に `@given` と、`@when` または `@then` を重ねて登録します。
`.feature` の前提に結果を確認する文が記述されている場合は、ならばと同じ検証の関数を `@given` でも登録し、
準備した状況が期待どおりであることを確かめます。「クーポン … を適用済みである」で適用が失敗した場合は、
前提が成り立たないため `assert` で失敗させます。

ステップ定義の関数のほかに、`coupon_steps.py` には次の関数を設けます。ステップとしては登録しません。

| 用語 | 関数名 | 戻り値 | 備考 |
|---|---|---|---|
| 買い物かごを用意する | `prepare_cart(context)` | `Cart` | 最初に呼ばれたときに `total_amount` と `membership_rank` から生成して `context.cart` に保持し、2回目以降は同じものを返す |
| クーポンを生成する | `create_coupon(context)` | `Coupon` | 背景で保持した券種コード・最低購入金額・割引上限額・有効期限から生成する |

`.feature` で「かつ」と記述されたステップは、直前のステップと同じ種別（`@given` または `@then`）で
定義します。金額は `:d` で整数として受け取り、`int` の引数とします。`Money` への変換はステップ定義の中で行います。

### ステップ定義が保持する状態

シナリオの中で共有する状態は、ステップ定義の関数が第1引数で受け取る `context` の属性に保持します。
背景の各ステップで受け取った値を属性に保持し、`Coupon` と `Cart` は最初に必要になったステップで生成します。
behave は、シナリオの中で設定された属性をそのシナリオの終了時に取り除くため、属性の値が別のシナリオに
持ち越されることはありません。属性の名前と型は次の表に従います。

| 用語 | 属性 | 型 | 設定するステップ |
|---|---|---|---|
| 券種コード | `coupon_code` | `CouponCode` | クーポン "{coupon_code}" が存在する |
| 最低購入金額 | `minimum_purchase_amount` | `Money` | クーポン "{coupon_code}" の最低購入金額は {minimum_purchase_amount:d} 円である |
| 割引上限額 | `maximum_discount_amount` | `Money` | クーポン "{coupon_code}" の割引上限額は {maximum_discount_amount:d} 円である |
| 有効期限 | `expiration_date` | `ExpirationDate` | クーポン "{coupon_code}" の有効期限は "{expiration_date}" である |
| ポイントの換算率 | `point_rate` | `PointRate` | ポイントは {points:d} ポイントを {yen:d} 円として計算する |
| 現在日時 | `now` | `datetime` | 現在日時は "{now}" である |
| 会員ランク | `membership_rank` | `MembershipRank` | 会員ランクは "{membership_rank}" である |
| 購入金額 | `total_amount` | `Money` | カートの購入金額は {total_amount:d} 円である |
| 買い物かご | `cart` | `Cart` | `prepare_cart` が最初に呼ばれたとき |
| 適用結果 | `result` | `CouponApplicationResult` | クーポン "{coupon_code}" を適用する、クーポン "{coupon_code}" を適用済みである |
| ポイントの利用結果 | `point_usage_result` | `PointUsageResult` | ポイントを {points:d} ポイント利用する |
| 直前の操作のエラーメッセージ | `last_error_message` | `str` | クーポンの適用とポイントの利用の各ステップ。「エラーメッセージ … が表示される」はこれを検証する |
| 割引計算 | `discount_calculation_service` | `DiscountCalculationService` | `features/environment.py` の `before_scenario` で生成する |

ドメインサービスは、behave のフックを記述する `features/environment.py` の `before_scenario` でシナリオごとに生成し、
`context` の属性に設定します。

`.feature` の文字列から日付と日時への変換はステップ定義で行います。有効期限の `"2026-09-30"` は
`date.fromisoformat` で `datetime.date` に、現在日時の `"2026-09-20 10:00:00"` は `datetime.fromisoformat` で
`datetime` に変換します。現在日時は、タイムゾーンを持たない日時として扱います。

背景の「割引額の端数は切り捨てる」「ポイントを利用しない」は値を受け取らないため、ステップ定義では何もしません。
切り捨ては `DiscountRate.apply_to` に固定し、ポイントを利用していない状態は買い物かごの初期状態とします。

割引額・ポイントによる値引き額・支払金額・利用ポイントの各ステップは、適用結果ではなく買い物かご（`context.cart`）を
検証します。クーポンの適用以外の操作（ポイントの利用、クーポンの解除）の後にも、これらの値を検証するためです。

## 補足

**1つの用語が1つのクラスになるとは限りません。**
最低購入金額、購入金額、支払金額、割引額は、概念としてはいずれも金額です。違いは、
どのような役割で用いられているかだけです。したがって、クラスは `Money` のみとし、役割は属性名で表します。
別のクラスに分けるのは、その概念だけが持つ制約がある場合や、取り違えを型で防ぎたい場合に限られます。

**.feature に現れない構成要素もあります。**
「ならば クーポンの適用は失敗する」「かつ エラーメッセージ … が表示される」を検証するには、
適用した結果を受け取る型が必要です。`CouponApplicationResult` がこれにあたります。

**値オブジェクトの内部も、この表で定義します。**
`Money` や `CouponCode` は、クラス名だけでは実装できません。保持する値まで定義して、
はじめてクラスとして記述できます。金額は円単位の整数で扱えるため `int` とし、
整数のみの計算にしています。

**値オブジェクトは `dataclass`、エンティティは通常のクラスで表現しています。**
`dataclass` に `frozen=True` を指定すると、属性を後から変更できず、保持する値で等しさを判定する
`__eq__` と `__hash__` が自動で生成されます。値オブジェクトに必要な性質がそのまま揃うため、
値オブジェクトはこれで実装します。エンティティは識別子で同一性を判定するため、`dataclass` の
自動生成に頼らず、通常のクラスとして `__eq__` と `__hash__` を券種コードで比較する形で実装し、
属性は読み取り専用の `property` で公開します。

**会員ランクは `Enum` で表現しています。**
取りうる値は一般・ゴールド・プラチナの3つに限られます。Python の `Enum` はメンバーに任意の値を
持たせることができ、`MembershipRank("一般")` のように値からメンバーを得る仕組みも備えているため、
日本語の名称を値に持つ `Enum` として実装します。名称からメンバーを得る操作には、ほかの言語と同じ
`of` という名前のクラスメソッドを用意し、ステップ定義が `Enum` の仕組みに直接依存しないようにします。

**日付は `date`、日時は `datetime` で表現しています。**
Python の標準ライブラリには、日付だけを表す `datetime.date` と、日時を表す `datetime.datetime` の
両方があります。有効期限は日単位で定められているため `date` で、現在日時は `datetime` で保持します。

**現在日時は `apply` の引数で受け取るようにしています。**
背景には「現在日時は "2026-09-20 10:00:00" である」が記述されています。この日時で有効期限を判定するには、
ドメインサービスが背景で指定された日時を使用する必要があります。ドメインサービスの内部で
`datetime.now()` のように実際の現在時刻を取得する実装にすると、背景の指定とは無関係に
実行した日の日時で判定されてしまい、シナリオの結果が実行日によって変わります。

**型の異なる結果を1つの属性に保持しません。**
クーポンの適用結果は `result`、ポイントの利用結果は `point_usage_result` に保持します。
「エラーメッセージ … が表示される」は、どちらの操作の後にも記述されるため、直前の操作のエラーメッセージを
`last_error_message` に保持して検証します。

**業務上の失敗と、プログラムの誤りを分けます。**
処理が正常に完了しない場合には、業務上の失敗とプログラムの誤りの2種類があり、この2つを区別して扱います。
クーポンを使えないことは業務上の失敗で、`.feature` にも「ならば クーポンの適用は失敗する」と
記述されているとおり、業務としては正常な結果です。したがって例外にはせず、`CouponApplicationResult` の
成否とエラーメッセージで呼び出し側に返します。一方、金額に負の値が渡されることはプログラムの誤りで、
仕様のどこにも記述されていません。この場合は `DomainError` を送出して処理を中断します。
対訳表に「業務ルール違反」として `DomainError` の行があるのは、この例外を表すためです。