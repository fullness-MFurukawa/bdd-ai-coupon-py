class DomainError(Exception):
    """業務ルール違反

    値オブジェクトやエンティティの制約に反する値を渡された場合に送出する。
    """

    def __init__(self, message: str) -> None:
        """業務ルール違反を生成する。

        Args:
            message: 開発側に向けた、違反の内容を表すメッセージ
        """
        super().__init__(message)
