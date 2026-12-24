"""Check two simultaneous row-level exclusion flags. Python 3, standard library only."""
import argparse
import csv
import sys
from pathlib import Path


def counts(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream)
        if sorted(rows.fieldnames or []) != ["duplicate", "id", "missing"]:
            raise ValueError("需要且仅需三列 id,missing,duplicate")
        ids = set()
        missing = duplicate = both = 0
        for row in rows:
            key = (row.get("id") or "").strip()
            flags = [row["missing"], row["duplicate"]]
            if None in row or not key or key in ids or any(x not in ("0", "1") for x in flags):
                raise ValueError(f"第 {rows.line_num} 行编号缺失或重复、列数不符，或标记并非 0/1")
            ids.add(key)
            m, d = map(int, flags)
            missing += m
            duplicate += d
            both += m * d
    if not ids:
        raise ValueError("数据为空")
    return len(ids), missing, duplicate, both


def main():
    parser = argparse.ArgumentParser(description="同一批记录中任一标记为 1 就剔除该行。")
    parser.add_argument("csv", type=Path)
    args = parser.parse_args()
    try:
        n, m, d, b = counts(args.csv)
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    print(f"原始记录    {n} 份")
    print(f"关键项缺失  {m} 份")
    print(f"重复提交    {d} 份")
    print(f"同时命中    {b} 份")
    print(f"实际剔除    {m + d - b} 份")
    print(f"最终保留    {n - m - d + b} 份")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
