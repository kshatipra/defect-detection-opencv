import numpy as np
import pytest

from inspector import Inspector
from samples import draw_part


@pytest.fixture(scope="module")
def inspector():
    return Inspector([draw_part("good", seed) for seed in range(20)])


@pytest.mark.parametrize("seed", range(100, 110))
def test_accepts_good_parts(inspector, seed):
    assert inspector.inspect(draw_part("good", seed)).is_good


@pytest.mark.parametrize("kind", ["scratch", "hole", "dent"])
@pytest.mark.parametrize("seed", range(100, 105))
def test_rejects_damaged_parts(inspector, kind, seed):
    assert not inspector.inspect(draw_part(kind, seed)).is_good


def test_box_is_where_the_defect_is(inspector):
    part = draw_part("good", 200)
    part[140:160, 210:230] = 40
    (x, y, width, height), = inspector.inspect(part).boxes
    assert (x, y, width, height) == pytest.approx((210, 140, 20, 20), abs=4)


def test_brighter_light_is_not_a_defect(inspector):
    brighter = np.clip(draw_part("good", 201).astype(int) + 30, 0, 255).astype(np.uint8)
    assert inspector.inspect(brighter).is_good
