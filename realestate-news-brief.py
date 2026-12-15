#!/usr/bin/env python3
"""부동산 뉴스 브리핑 표 — 키워드별 부동산 뉴스 헤드라인(제목·언론사·발행일·링크)을 표로 모아 아침 브리핑에 씁니다."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())
