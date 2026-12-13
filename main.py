"""One exact Bitcoin price call for Friday Dec 18, 2026, with its reason.

Anchored on the Dec 13, 2026 spot print near $47,681: nine straight red
weeks and extreme fear leave positioning crowded short, so covering into
the Dec 18 triple-witching expiry lifts price modestly even after the
Fed's rate hike that week. Pure standard library, fully deterministic.
"""

import os

LINE = (
    "BTC $48,240 on Friday Dec 18: nine straight red weeks and extreme "
    "fear crowd the shorts, so covering into triple-witching lifts it "
    "despite the Fed hike."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
