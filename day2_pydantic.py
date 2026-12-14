"""Day 2 exercise: validate structured data with Pydantic.

Твоя задача — заполнить два поля в модели Summary.
"""
import sys

from pydantic import BaseModel, ValidationError


class Summary(BaseModel):
    title: str
    points: list[str]

good = '{"title": "Токены", "points": ["кусочки текста", "единица счёта"]}'
bad = '{"title": "Токены", "points": "кусочки текста"}'


def check(raw: str) -> None:
    try:
        summary = Summary.model_validate_json(raw)
        print("OK:", summary)
        print("title:", summary.title)
        print("points:", summary.points)
    except ValidationError as error:
        print("ERROR:")
        print(error)


if __name__ == "__main__":
    check(good)
    check(bad)
