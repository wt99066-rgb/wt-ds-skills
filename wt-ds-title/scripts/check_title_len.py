#!/usr/bin/env python3
"""拼多多标题字符数校验：汉字按 2 字符折算，字母/数字/半角符号按 1 字符折算。

用法：
    python check_title_len.py "标题一" "标题二"
    python check_title_len.py --stdin   # 每行一条标题
"""

import sys

TARGET = 60
TOLERANCE = 4  # 允许 56-64


def count(text):
    fullwidth = sum(2 if ord(ch) > 127 else 1 for ch in text)
    han = sum(1 for ch in text if "\u4e00" <= ch <= "\u9fff")
    return fullwidth, han


def check(text):
    text = text.strip()
    if not text:
        return None
    fw, han = count(text)
    low, high = TARGET - TOLERANCE, TARGET + TOLERANCE
    if fw < low:
        status = "偏短"
    elif fw > high:
        status = "超长"
    else:
        status = "合格"
    return fw, han, status


def main():
    args = sys.argv[1:]
    items = []
    if not args:
        items = [line.rstrip("\n") for line in sys.stdin if line.strip()]
    elif args[0] == "--stdin":
        items = [line.rstrip("\n") for line in sys.stdin if line.strip()]
    else:
        items = args

    if not items:
        print("用法: python check_title_len.py \"标题\" ...")
        return 1

    bad = 0
    for i, t in enumerate(items, 1):
        r = check(t)
        if r is None:
            continue
        fw, han, status = r
        if status != "合格":
            bad += 1
        need = ""
        if status == "偏短":
            need = f"，需补约 {(TARGET - fw + 1) // 2} 个汉字"
        elif status == "超长":
            need = f"，需减约 {(fw - TARGET + 1) // 2} 个汉字"
        print(f"{i}. [{status}] 字符数={fw} 汉字数={han}{need} | {t}")
    print(f"共 {len(items)} 条，不合格 {bad} 条（合格区间 {TARGET - TOLERANCE}-{TARGET + TOLERANCE} 字符）")
    return 0 if bad == 0 else 2


if __name__ == "__main__":
    sys.exit(main())
