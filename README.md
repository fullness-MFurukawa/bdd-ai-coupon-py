# bdd-ai-coupon-py

note の連載「BDD × AI」のサンプルコードです。Gherkin で記述した仕様（`.feature`）を、
Python と behave で実行します。

同じ `.feature` を他の言語でも実行します。言語ごとにリポジトリを分けていますが、
`.feature` の記述はすべて同一です。

| 言語 | リポジトリ |
|------|-----------|
| Java | [bdd-ai-coupon-java](https://github.com/fullness-MFurukawa/bdd-ai-coupon-java) |
| C# | [bdd-ai-coupon-cs](https://github.com/fullness-MFurukawa/bdd-ai-coupon-cs) |
| Go | [bdd-ai-coupon-go](https://github.com/fullness-MFurukawa/bdd-ai-coupon-go) |
| TypeScript | [bdd-ai-coupon-ts](https://github.com/fullness-MFurukawa/bdd-ai-coupon-ts) |
| Python | bdd-ai-coupon-py（本リポジトリ） |

---

## 連載記事

| 記事 | タイトル |
|------|---------|
| 第2回 | [仕様がそのまま品質基準になる——AIと作るGherkin（ガーキン）入門](https://note.com/fullness_dev/n/n8afa12c67ee3) |
| Python編-① | [仕様から実装へ（Python編-①）——.feature を実行するコードを AI に生成させる](https://note.com/fullness_dev/n/nd476af545ec2) |
| Python編-② | [仕様から実装へ（Python編-②）——シナリオを成功させる処理を AI に生成させる](https://note.com/fullness_dev/n/ncf7408afe7eb) |
| Python編-③ | [仕様から実装へ（Python編-③）——残りのシナリオをすべて成功させる](https://note.com/fullness_dev/n/n325e5d02d0af) |

記事の公開時点のコードは、タグから取得できます。記事の手順に沿って実行する場合は、
対応するタグをチェックアウトしてください。

```bash
git clone https://github.com/fullness-MFurukawa/bdd-ai-coupon-py.git
cd bdd-ai-coupon-py
git checkout v3   # Python編-③の公開時点（Python編-①は v1、Python編-②は v2）
python3.14 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

| タグ | 状態 |
|------|------|
| `v1` | ドメインモデルのスケルトンとステップ定義のひな型。15ステップが定義済みで、最初のステップが pending で停止する |
| `v2` | 「購入金額が最低購入金額に 1 円足りない場合はクーポンを使えない」シナリオが成功する。割引額の計算は未実装 |
| `v3` | 15件のシナリオがすべて成功する。割引率による割引額の計算、割引上限、端数の切り捨て、ポイントとの併用を実装済み |

---

## 題材

ECサイトのクーポン機能を題材としています。購入金額や会員ランク、有効期限、
ポイントとの併用可否によって、クーポンを使えるかどうかと割引額が決まります。

要件とシナリオの詳細は第2回の記事を参照してください。

---

## 実行環境

| 項目 | バージョン |
|------|-----------|
| Python | 3.14 |
| behave | 1.3.3 |
| mypy | 2.4 |

### VS Code の拡張機能

| 拡張機能 | 発行元 |
|---------|-------|
| Python | Microsoft |
| Cucumber | Cucumber（CucumberOpen） |

Python の拡張機能には、言語サポート、補完、仮想環境の選択が含まれます。
Cucumber の拡張機能は、`.feature` の構文強調と補完を提供します。

---

## 実行方法

仮想環境を有効にした状態で実行します。

```bash
source .venv/bin/activate
behave
```

`behave` は `features/` の `.feature` を読み込み、`features/steps/` のステップ定義と照合します。
どちらの場所も behave が定めたもので、設定ファイルはありません。
behave は既定で、未定義や未実装のステップを含むシナリオを失敗として扱い、終了コードも 0 以外になります。

型検査は次のコマンドで行います。

```bash
mypy src
```

---

## ディレクトリ構成

```
bdd-ai-coupon-py/
├── docs/
│   ├── glossary.md                       対訳表（ユビキタス言語と実装名の対応）
│   └── decisions.md                      業務上の判断の記録
├── src/
│   └── coupon/
│       └── domain/
│           ├── model/                    値オブジェクト・エンティティ
│           ├── service/                  ドメインサービス
│           └── error/                    DomainError
├── features/
│   ├── coupon.feature                    .feature
│   ├── environment.py                    behave のフック
│   └── steps/                            ステップ定義
├── CLAUDE.md                             Claude Code への指示（規約）
└── pyproject.toml                        プロジェクトの設定（依存パッケージ、mypy の設定）
```

ドメインモデルを `src` の下のパッケージにしているのは、ステップ定義から `coupon.domain.model` のように
パッケージ名で import するためです。`pip install -e ".[dev]"` の編集可能モードにより、
`src` の下のパッケージは複製されずにそのまま参照されます。

### 設計方針

詳細は [CLAUDE.md](CLAUDE.md) に記述しています。主な方針は次のとおりです。

- 値オブジェクトは `@dataclass(frozen=True)` で実装し、同値性の判定は自動生成に任せます
- エンティティは通常のクラスで実装し、属性は読み取り専用の `property` で公開して、
  同一性は識別子を比較する `__eq__` と `__hash__` で判定します
- エンティティには、業務上の判断を表すメソッドを持たせます
- 買い物かごは、クーポンの適用とポイントの利用状態を持ちます。状態は `_` で始まる非公開の属性に保持して
  読み取り専用の `property` で公開し、状態を変更するメソッドは、`.feature` の操作（クーポンの適用と解除、
  ポイントの利用）に対応するものに限ります
- クーポンを使えないことは業務上の正常な結果として `CouponApplicationResult` で返し、
  業務上の制約に反する値は `DomainError` を送出して報告します
- すべての関数とメソッドに型ヒントを記述し、`mypy --strict` で検査します
- ドメイン層は Web フレームワークや ORM に依存させません

---

## 対訳表

ユビキタス言語は日本語、Python のクラス名は英語になります。訳し方が一つに決まらないため、
どの用語をどの名前で実装するかを [docs/glossary.md](docs/glossary.md) にまとめています。

他の言語のリポジトリにも同じ表を配置しています。言語ごとに変わるのは実装名の列だけです。

---

## ライセンス

MIT License

本リポジトリのコードは、自由に複製・改変してご利用いただけます。