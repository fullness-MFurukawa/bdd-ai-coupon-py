from dataclasses import dataclass


@dataclass(frozen=True)
class PointUsageResult:
    """ポイントの利用結果

    ポイントを使えないことは業務上の正常な結果であるため、例外ではなくこの型で返す。
    """

    successful: bool  # 成否
    error_message: str  # エラーメッセージ（成功時は空文字列）

    @classmethod
    def success(cls) -> "PointUsageResult":
        """ポイント利用の成功

        Returns:
            成否が True、エラーメッセージが空文字列の利用結果
        """
        return cls(successful=True, error_message="")

    @classmethod
    def failure(cls, error_message: str) -> "PointUsageResult":
        """ポイント利用の失敗

        Args:
            error_message: エラーメッセージ

        Returns:
            成否が False の利用結果
        """
        return cls(successful=False, error_message=error_message)
