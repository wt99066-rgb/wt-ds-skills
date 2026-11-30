#!/usr/bin/env python3
"""SKU 名称校验：汉字数 <= 40、含法定净含量写法、无禁词。

用法：
    python check_sku_name.py "SKU名称1" "SKU名称2"
    python check_sku_name.py --stdin    # 每行一条
"""

import re
import sys

MAX_HAN = 40

# 需要出现类似 150g / 1.5kg / 500ml / 2L 的法定规格
SPEC_PATTERN = re.compile(r"\d+(?:\.\d+)?\s*(?:kg|g|ml|l|L|KG|ML|G)", re.IGNORECASE)

# 模糊规格与夸张表述
VAGUE = ["一大袋", "一大盒", "一大包", "超值装", "家庭份", "约", "大份", "适量", "若干", "满满"]
BANNED = ["最", "第一", "顶级", "纯天然", "零添加", "绝对", "100%", "全网", "国家级", "唯一", "根治", "治疗"]


def han_count(text):
    return sum(1 for ch in text if "\u4e00" <= ch <= "\u9fff")


def check(name):
    name = name.strip()
    if not name:
        return None
    issues = []
    han = han_count(name)
    if han > MAX_HAN:
        issues.append(f"汉字数 {han} 超过 {MAX_HAN}")
    if not SPEC_PATTERN.search(name):
        issues.append("缺少法定净含量写法（如 150g / 500ml）")
    for w in VAGUE:
        if w in name:
            issues.append(f"模糊规格：{w}")
    for w in BANNED:
        if w in name:
            issues.append(f"违禁/夸大词：{w}")
    return han, issues


def main():
    args = sys.argv[1:]
    if not args:
        items = [l.rstrip("\n") for l in sys.stdin if l.strip()]
    elif args[0] == "--stdin":
        items = [l.rstrip("\n") for l in sys.stdin if l.strip()]
    else:
        items = args

    if not items:
        print("用法: python check_sku_name.py \"SKU名称\" ...")
        return 1

    bad = 0
    for i, t in enumerate(items, 1):
        r = check(t)
        if r is None:
            continue
        han, issues = r
        if issues:
            bad += 1
            print(f"{i}. [不合格] 汉字={han} | {'；'.join(issues)} | {t}")
        else:
            print(f"{i}. [合格] 汉字={han} | {t}")
    print(f"共 {len(items)} 条，不合格 {bad} 条")
    return 0 if bad == 0 else 2


if __name__ == "__main__":
    sys.exit(main())
