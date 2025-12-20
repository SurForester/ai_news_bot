# Схемы данных
from pydantic import BaseModel, Field, AnyHttpUrl
from datetime import datetime
from uuid import UUID


""" Схема данных новости """
class NewsItem(BaseModel):
    id: str = Field(
        ...,
        description="uuid новости",
        examples=["asd5aag8as5dg348dfas4"]
    )
    title: str = Field(
        ...,
        min_length=1,
        max_length=300,
        description="Заголовок новсти",
        examples=["Вышла новая версия Python 3.15", "Знакомьтесь с новым фреймворком"]
    )
    url: AnyHttpUrl = Field(
        ...,
        description="Оригинальный url новсти",
        examples=["https://habr.com/ru/articles/12345"]
    )
    summary: str | None = Field(
        default=None,
        description="Короткое описание новсти",
        examples=["Краткий обзор новых функций и изменений Python 3.15"]
    )
    source: str  = Field(
        ...,
        min_length=1,
        max_length=100,
        description="Имя источника",
        examples=["РБК"]
    )
    published_at: datetime  = Field(
        ...,
        description="Время публикации на источнике новости",
        examples=["2025-01-01T00:00:00Z"]
    )
    raw_text: str = Field(
        ...,
        min_length=1,
        max_length=300,
        description="Текст из Telegram",
        examples=["Сообщение из телеграм канала"]
    )
    keywords: list[str] = Field(
        default_factory=list,
        description="Список ключевых слов",
        examples=[["Python", "FastAPI"]]
    )


""" Схема данных поста в Telegram канале """
class Post(BaseModel):
    id: str = Field(
        ...,
        description="uuid поста в Telegram",
        examples=["asd5aag8as5dg348dfas4"]
    )
    news_id: str = Field(
        ...,
        description="uuid новости, по которой вышел пост",
        examples=["asd5aag8as5dg348dfas4"]
    )
    generated_text: str = Field(
        ...,
        description="сгенерированный текст поста",
        examples=["Этот пост сгенерирован АИ"]
    )
    published_at: datetime = Field(
        ...,
        description="Время публикации поста в канале",
        examples=["2025-01-01T00:00:00Z"]
    )
    status: str = Field(
        ...,
        description="Статус размещения поста в канале Telegram",
        examples=["new", "generated", "published", "failed"]
    )


""" Схема данных источников информации """
class Source(BaseModel):
    id: int = Field(
        ...,
        description="id источника",
        examples=[1, 2]
    )
    type: str = Field(
        ...,
        description="тип источника новостей",
        examples=["site", "tg"]
    )
    name: str = Field(
        ...,
        min_length=1,
        max_length=300,
        description="Наименование источника новостей",
        examples=["Хабр"]
    )
    url: AnyHttpUrl = Field(
        ...,
        description="Оригинальный url новсти",
        examples=["https://habr.com/ru/articles/12345"]
    )
    enabled: bool = Field(
        default=False,
        description="Доступность источника новостей",
        examples=["true"]
    )


""" Схема данных слова """
class Keywords(BaseModel):
    id: int = Field(
        ...,
        description="id ключевого слова",
        examples=[1, 2]
    )
    word: str  = Field(
        ...,
        min_length=1,
        max_length=100,
        description="Ключевое слово новости",
        examples=["python", "fastapi"]
    )