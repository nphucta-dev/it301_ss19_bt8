import pytest
from kiem_tra_xep_hang import check_ranking

@pytest.mark.parametrize('ranking, expected', [
    ([], 'Đúng thứ tự'),
    ([('07:00', 250, 'Z'), ('07:00', 250, 'A')], 'Đúng thứ tự'),
    ([('05:00', 250, 'A'), ('06:00', 290, 'B'), ('07:00', 275, 'C')], 'Sai ở vị trí 2: B đứng trước C'),
    ([('09:15', 250, 'A'), ('05:30', 250, 'B'), ('10:00', 275, 'C')], 'Sai ở vị trí 1: A đứng trước B'),
    ([('07:00', 310, 'A')], 'Đúng thứ tự'),
])
def test_ranking(ranking, expected):
    original = ranking.copy()
    assert check_ranking(ranking) == expected
    assert ranking == original
