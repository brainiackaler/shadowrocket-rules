"""检查已发布订阅和 rules 目录中的每个规则集。"""

import re
from pathlib import Path

LABEL = re.compile(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?")


def valid_domain(domain):
    labels = domain.split(".")
    return (
        len(domain) <= 253
        and len(labels) >= 2
        and not labels[-1].isdigit()
        and all(LABEL.fullmatch(label) for label in labels)
    )


def check_rules(path):
    if path.is_symlink() or not path.is_file():
        raise SystemExit(f"{path} 必须为普通文件")
    seen = {}
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        kind, _, domain = line.partition(",")
        if kind not in {"DOMAIN", "DOMAIN-SUFFIX"} or not valid_domain(domain):
            raise SystemExit(f"{path}:{number} 规则类型或域名格式错误")
        key = domain.lower()
        if key in seen:
            raise SystemExit(f"{path}:{number} 域名与第 {seen[key]} 行重复")
        seen[key] = number
    if not seen:
        raise SystemExit(f"{path} 没有有效规则")
    print(f"{path} 共 {len(seen)} 条规则")


if __name__ == "__main__":
    files = sorted(Path("rules").glob("*.list"))
    missing = {"Bybit.list", "Supercell.list"} - {path.name for path in files}
    if missing:
        raise SystemExit(f"缺少订阅文件 {', '.join(sorted(missing))}")
    for path in files:
        check_rules(path)
