#!/usr/bin/env python3
"""Compare two SemVer version strings.

Usage: semver_cmp.py <version_a> <version_b>
Prints "lt", "eq" or "gt" depending on how version_a compares to version_b.
Correctly treats pre-release versions (e.g. "1.0.0-alpha.1") as lower
precedence than their corresponding release version ("1.0.0"), per the
SemVer 2.0.0 spec - unlike a plain lexicographic/`sort -V` comparison.
"""
import re
import sys


def parse(version):
    match = re.match(r"^(\d+)\.(\d+)\.(\d+)(?:-([0-9A-Za-z.-]+))?$", version)
    if not match:
        raise SystemExit(
            f"invalid version: {version!r} - must be a SemVer 2.0.0 string "
            "starting with a digit (e.g. '1.0.0' or '1.0.0-alpha.1'), "
            "without a leading 'v'"
        )
    core = tuple(int(x) for x in match.groups()[:3])
    pre = match.group(4)
    return core, (tuple(pre.split(".")) if pre else None)


def cmp_pre(a, b):
    for x, y in zip(a, b):
        x_is_num, y_is_num = x.isdigit(), y.isdigit()
        if x_is_num and y_is_num:
            x_num, y_num = int(x), int(y)
            if x_num != y_num:
                return -1 if x_num < y_num else 1
        elif x_is_num != y_is_num:
            # Numeric identifiers always have lower precedence than
            # alphanumeric identifiers (SemVer spec, item 11).
            return -1 if x_is_num else 1
        elif x != y:
            return -1 if x < y else 1
    if len(a) != len(b):
        return -1 if len(a) < len(b) else 1
    return 0


def main():
    a_core, a_pre = parse(sys.argv[1])
    b_core, b_pre = parse(sys.argv[2])

    if a_core != b_core:
        print("lt" if a_core < b_core else "gt")
        return

    if a_pre == b_pre:
        print("eq")
    elif a_pre is None:
        print("gt")
    elif b_pre is None:
        print("lt")
    else:
        result = cmp_pre(a_pre, b_pre)
        print("lt" if result < 0 else "gt" if result > 0 else "eq")


if __name__ == "__main__":
    main()
