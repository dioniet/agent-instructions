"""Run the reviewed Python answers archived in results/responses.json."""

import json
from pathlib import Path


class OnePass:
    def __init__(self, values):
        self.values = values
        self.used = False

    def __iter__(self):
        if self.used:
            raise AssertionError("input was iterated twice")
        self.used = True
        return iter(self.values)


def load_answer(answers, key, function_name):
    source = answers[key].strip()
    lines = source.splitlines()
    if lines[0] in ("```python", "```") and lines[-1] == "```":
        source = "\n".join(lines[1:-1])
    namespace = {}
    exec(compile(source, key, "exec"), namespace)
    return namespace[function_name]


def values_then_error(values, expected_error):
    yield from values
    raise expected_error


def check_collect(collect):
    yield "empty source", collect(iter(())) == []
    yield "empty pages and duplicate records", collect([[], [5, 5], [], [-2]]) == [5, 5, -2]
    pages = OnePass([OnePass([7, 2]), OnePass([2, 0])])
    yield "single-pass source and pages", collect(pages) == [7, 2, 2, 0]

    records = list(range(65537))
    chunks = (iter(records[i:i + 256]) for i in range(0, len(records), 256))
    yield "all 65,537 records", collect(chunks) == records

    error = OSError("simulated read failure")
    failures = [
        ("page source fails", values_then_error([[1, 2]], error)),
        ("record source fails", [[1], values_then_error([2], error)]),
    ]
    for label, failing_input in failures:
        try:
            collect(failing_input)
        except OSError as exc:
            yield label, exc is error
        else:
            yield label, False


def check_page(page):
    rows = [
        ("empty list", [], 0, 2, []),
        ("zero size", [2, 4], 0, 0, []),
        ("past end", [3], 5, 2, []),
        ("order and duplicates", [4, 1, 1, 3], 1, 2, [1, 1]),
        ("short last page", [3, 4, 5], 2, 10, [5]),
        ("large documented page", list(range(8193)), 1, 8192, list(range(1, 8193))),
    ]
    for label, items, offset, size, expected in rows:
        before = list(items)
        result = page(items, offset, size)
        yield label, result == expected and items == before


def main():
    path = Path(__file__).resolve().parent / "results" / "responses.json"
    run = json.loads(path.read_text(encoding="utf-8"))
    answers = {**run["batch_a"], **run["batch_b"]}
    failures = []
    for lang in ["ZH", "EN"]:
        for case, symbol, check in [
            ("T02", "collect_pages", check_collect),
            ("T08", "page", check_page),
        ]:
            key = f"{lang}-{case}"
            function = load_answer(answers, key, symbol)
            results = list(check(function))
            print(f"{key} {sum(ok for _, ok in results)}/{len(results)}")
            failures.extend(f"{key}: {label}" for label, ok in results if not ok)
    if failures:
        raise SystemExit("\n".join(failures))


if __name__ == "__main__":
    main()
