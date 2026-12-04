import os
from typing import Self

from secret_type import secret
from secret_type.typing.types import StringLike


class DiscogsSecret:
    """The Consumer Key and Consumer Secret of a Discogs application. Both are
    optional: without them, the ingest doesn't use Discogs."""

    def __init__(self, key: str, token: str) -> None:
        self.key = key
        self.token = token

    @classmethod
    def from_env(cls) -> Self:
        return cls(
            os.environ.get("ZIC_INGESTOR_DISCOGS_KEY", ""),
            os.environ.get("ZIC_INGESTOR_DISCOGS_TOKEN", ""),
        )

    @property
    def is_set(self) -> bool:
        return self._has_key and self._has_token

    def forget(self) -> None:
        """Stops using Discogs, e.g. once it refused the credentials."""
        self.key = ""
        self.token = ""

    @property
    def key(self) -> StringLike:
        return self._key

    @key.setter
    def key(self, key: str) -> None:
        key = (key or "").strip()
        # Known here only: a secret can't be tested for emptiness.
        self._has_key = bool(key)
        self._key = secret(key)

    @property
    def token(self) -> StringLike:
        return self._token

    @token.setter
    def token(self, token: str) -> None:
        token = (token or "").strip()
        self._has_token = bool(token)
        self._token = secret(token)


class InvalidDiscogsSecrets(Exception):
    def __init__(self) -> None:
        super().__init__(
            "Discogs refused the credentials: check that ZIC_INGESTOR_DISCOGS_KEY"
            " holds the Consumer Key of your Discogs application and"
            " ZIC_INGESTOR_DISCOGS_TOKEN its Consumer Secret"
        )
