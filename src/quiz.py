#!/usr/bin/env python3
"""外国哲学考研自测小程序。

用法：
    python3 src/quiz.py --count 5            随机抽 5 题
    python3 src/quiz.py --period 德国古典     只测某个时期
    python3 src/quiz.py --list               列出全部题目与要点

答题方式：看到题目后输入你的答案要点（可打关键词），
程序按关键词覆盖率粗略判分，并显示参考要点供对照。
"""
from __future__ import annotations

import argparse
import json
import random
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data" / "questions.json"


def load_questions(period: str | None = None) -> list[dict]:
    questions = json.loads(DATA.read_text(encoding="utf-8"))
    if period:
        questions = [q for q in questions if q["period"] == period]
    return questions


def score(answer: str, keywords: list[str]) -> float:
    if not keywords:
        return 0.0
    hit = sum(1 for k in keywords if k in answer)
    return hit / len(keywords)


def run_quiz(questions: list[dict], count: int) -> float:
    picked = random.sample(questions, min(count, len(questions)))
    total = 0.0
    for i, q in enumerate(picked, 1):
        print(f"\n[{i}/{len(picked)}]（{q['period']} · {q['type']}）{q['question']}")
        try:
            answer = input("你的答案要点（直接回车跳过）：").strip()
        except EOFError:
            answer = ""
        s = score(answer, q["keywords"])
        total += s
        print(f"关键词覆盖率：{s:.0%}")
        print("参考要点：")
        for point in q["points"]:
            print(f"  - {point}")
    avg = total / len(picked) if picked else 0.0
    print(f"\n自测完成：平均覆盖率 {avg:.0%}（共 {len(picked)} 题）")
    return avg


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="外国哲学考研自测")
    p.add_argument("--count", type=int, default=5, help="抽题数量（默认 5）")
    p.add_argument("--period", help="只测某个时期：古希腊/中世纪/近代/德国古典/现代")
    p.add_argument("--list", action="store_true", help="列出全部题目与要点")
    args = p.parse_args(argv)

    questions = load_questions(args.period)
    if not questions:
        print("没有符合条件的题目。时期可选：古希腊、中世纪、近代、德国古典、现代",
              file=sys.stderr)
        return 1
    if args.list:
        for q in questions:
            print(f"（{q['period']} · {q['type']}）{q['question']}")
            for point in q["points"]:
                print(f"  - {point}")
        return 0
    run_quiz(questions, args.count)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
