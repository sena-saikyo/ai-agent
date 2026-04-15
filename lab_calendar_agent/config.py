"""設定値の読み込みを担うモジュール。"""

from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv


# 実行ディレクトリ差異を吸収するため、モジュールと同階層の .env を優先して読み込む。
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")
# 念のためカレントディレクトリ側の .env も読む（存在すれば上書き可能）。
load_dotenv()


OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
GOOGLE_CLIENT_SECRET_FILE = os.getenv("GOOGLE_CLIENT_SECRET_FILE", "")
GOOGLE_CALENDAR_ID = os.getenv("GOOGLE_CALENDAR_ID", "primary")
TIMEZONE = os.getenv("TIMEZONE", "Asia/Tokyo")


TOKEN_FILE = BASE_DIR / "token.json"
SCOPES = ["https://www.googleapis.com/auth/calendar"]


def _raise_missing(var_names: list[str]) -> None:
    joined = ", ".join(var_names)
    raise ValueError(f"必須環境変数が不足しています: {joined}")


def validate_openai_settings() -> None:
    """OpenAI API を利用するために必要な設定値をチェックする。"""
    if not OPENAI_API_KEY:
        _raise_missing(["OPENAI_API_KEY"])


def validate_google_settings() -> None:
    """Google Calendar API を利用するために必要な設定値をチェックする。"""
    if not GOOGLE_CLIENT_SECRET_FILE:
        _raise_missing(["GOOGLE_CLIENT_SECRET_FILE"])


def validate_required_settings() -> None:
    """後方互換用。OpenAI/Google の必須設定を両方チェックする。"""
    missing = []
    if not OPENAI_API_KEY:
        missing.append("OPENAI_API_KEY")
    if not GOOGLE_CLIENT_SECRET_FILE:
        missing.append("GOOGLE_CLIENT_SECRET_FILE")
    if missing:
        _raise_missing(missing)
