"""出典ページのルールを、APIや機密設定を使わずに検証する。"""

import pytest

from app.gate import CHECK_NAMES, check_answer


@pytest.mark.parametrize(("answer", "retrieved", "expected"), [
    ("固定します（第2回・PDF p.52）", {(2, 52)}, True),
    ("固定します（第2回・PDF p.99）", {(2, 52)}, False),
    ("第2回・PDF p.51, p.52", {(2, 51), (2, 52)}, True),
    ("第2回・PDF p.51, p.99", {(2, 51), (2, 52)}, False),
    ("第2回・PDF p.51, p.52", {(2, 52)}, False),
    ("第2回 PDF p.51、p.52、第3回・PDF p.12", {(2, 51), (2, 52), (3, 12)}, True),
    ("第3回・PDF p.52", {(2, 52)}, False),
    ("第2回・PDF p.52", set(), False),
    ("出典なし", {(2, 52)}, False),
])
def test_source_pages_rule(answer, retrieved, expected):
    checks = check_answer(answer, ["search_materials"], [], 2, retrieved)
    assert checks["source_pages"] is expected
    assert checks.keys() <= CHECK_NAMES.keys()
