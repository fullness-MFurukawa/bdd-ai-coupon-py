# 対訳表

ユビキタス言語（日本語）と、Python の実装名の対応を定めます。クラス名・属性名・メソッド名は、
この表に従って記述します。表に無い用語が必要になった場合は、名前を定める前に確認してください。

対象は、`features/coupon.feature` のうち、背景と
「購入金額が最低購入金額に 1 円足りない場合はクーポンを使えない」シナリオに必要な範囲です。
シナリオを追加するたびに、この表も更新します。

| ユビキタス言語 | 分類 | クラス | 属性・メソッド | 備考 |
|---|---|---|---|---|
| 金額 | 値オブジェクト | `Money` | | 負の値を許さない。`@dataclass(frozen=True)`。コンストラクタの引数の名前は `amount` |
| 会員ランク | 値オブジェクト | `MembershipRank` | `of(str)` | `Enum` とし、一般 `GENERAL`・ゴールド `GOLD`・プラチナ `PLATINUM` の3つのメンバーを持つ。メンバーの値は日本語の名称。`of` は日本語の名称からメンバーを得るクラスメソッドで、引数の名前は `display_name` |
| 有効期限 | 値オブジェクト | `ExpirationDate` | | 当日まで有効。`@dataclass(frozen=True)`。コンストラクタの引数の名前は `date` |
| 券種コード | 値オブジェクト | `CouponCode` | | クーポンを識別する。`@dataclass(frozen=True)`。コンストラクタの引数の名前は `value` |
| 適用結果 | 値オブジェクト | `CouponApplicationResult` | | 成否・エラーメッセージ・割引額・支払金額。`@dataclass(frozen=True)`。コンストラクタの引数は `successful`、`error_message`、`discount_amount`、`payment_amount` の順 |
| クーポン | エンティティ | `Coupon` | `__eq__`、`__hash__` | 識別子は券種コード。同一性は券種コードで判定する。コンストラクタの引数の名前は `coupon_code`、`minimum_purchase_amount`、`maximum_discount_amount`、`expiration_date` |
| 買い物かご | エンティティ | `Cart` | | コンストラクタの引数の名前は `total_amount`、`membership_rank` |
| 割引計算 | ドメインサービス | `DiscountCalculationService` | | |
| クーポンを適用する | メソッド | `DiscountCalculationService` | `apply(Coupon, Cart, datetime)` | 戻り値は `CouponApplicationResult`、引数の名前は `coupon`、`cart`、`now`、ステップ定義はこれを呼び出す |
| クーポンが使えるか | メソッド | `DiscountCalculationService` | `can_apply(Coupon, Cart, datetime)` | 戻り値は `bool`、引数の名前は `coupon`、`cart`、`now` |
| 業務ルール違反 | 例外 | `DomainError` | `__init__(str)` | `Exception` を継承、値オブジェクトやエンティティの制約に反する値を渡された場合に送出する。引数の名前は `message`。原因となる例外を包む場合は `raise … from` を使用する |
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
| ならば | 支払金額は {payment_amount:d} 円である | `payment_amount_is` | `payment_amount: int` |

関数名は、前提では状況を表す名前（`coupon_exists` など）、もしでは動詞から始まる名前（`apply_coupon`）、
ならばでは検証する内容を表す名前（`coupon_application_fails` など）とします。

`.feature` で「かつ」と記述されたステップは、直前のステップと同じ種別（`@given` または `@then`）で
定義します。金額は `:d` で整数として受け取り、`int` の引数とします。`Money` への変換はステップ定義の中で行います。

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

**業務上の失敗と、プログラムの誤りを分けます。**
処理が正常に完了しない場合には、業務上の失敗とプログラムの誤りの2種類があり、この2つを区別して扱います。
クーポンを使えないことは業務上の失敗で、`.feature` にも「ならば クーポンの適用は失敗する」と
記述されているとおり、業務としては正常な結果です。したがって例外にはせず、`CouponApplicationResult` の
成否とエラーメッセージで呼び出し側に返します。一方、金額に負の値が渡されることはプログラムの誤りで、
仕様のどこにも記述されていません。この場合は `DomainError` を送出して処理を中断します。
対訳表に「業務ルール違反」として `DomainError` の行があるのは、この例外を表すためです。