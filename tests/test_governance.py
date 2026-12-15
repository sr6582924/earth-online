"""Illustrative two-candidate rules for pre-screened, synthetic inputs. / 使用预审过的合成数据模拟双候选规则。"""

import unittest

from test_examples import read_json


def route(left, right):
    # Scope has already been resolved by a hypothetical spatial review. / 假设已通过空间审核确定地物范围。
    if left["scope"] != right["scope"]:
        return "independent"
    if left["base"] != right["base"]:
        return "rebase"
    return "merge credits" if left["digest"] == right["digest"] else "compare"


def winner(panel, authors, ballots, *, base, current):
    """Assume voting has closed and independent review has cleared both options. / 假设投票结束且两项候选都通过独立审核。"""
    if len(set(panel)) != 5 or len(panel) != 5 or set(panel) & set(authors):
        raise ValueError("Invalid panel / 无效的评审名单")
    if base != current:
        return None
    votes = {}
    for person, choice in ballots:
        if person in panel and choice in ("A", "B"):
            votes.setdefault(person, choice)  # First valid vote is final. / 以首张有效票为准。
    a = list(votes.values()).count("A")
    b = len(votes) - a
    if len(votes) < 3 or a == b:
        return None
    return "A" if a > b else "B"


class GovernanceTests(unittest.TestCase):
    def setUp(self):
        self.panel = range(5)
        self.authors = {5, 6}

    def decide(self, choices, current=1):
        return winner(self.panel, self.authors, enumerate(choices), base=1, current=current)

    def test_adjacent_buildings_and_duplicates(self):
        def candidate(side):
            region = read_json(f"examples/{side}.json")
            return dict(scope=(region["features"][0]["id"], "mesh", "demo"),
                        base=region["revision"], digest="sample")

        west = candidate("west")
        self.assertEqual(route(west, candidate("east")), "independent")
        self.assertEqual(route(west, west.copy()), "merge credits")
        self.assertEqual(route(west, dict(west, digest="other")), "compare")
        self.assertEqual(route(west, dict(west, base=2)), "rebase")

    def test_higher_count(self):
        self.assertEqual(self.decide("ABABA"), "A")
        self.assertEqual(self.decide("ABB"), "B")

    def test_no_decision(self):
        for votes in ("AABB-", "AA", "-----"):
            self.assertIsNone(self.decide(votes))

    def test_replayed_votes_and_outsiders(self):
        votes = [(0, "A"), (0, "B"), (1, "B"), (2, "A"), (5, "B"), (9, "B")]
        self.assertEqual(winner(self.panel, self.authors, votes, base=1, current=1), "A")

    def test_author_or_duplicate_on_panel(self):
        for panel in ([0, 1, 2, 3, 5], [0, 1, 2, 3, 3]):
            with self.assertRaises(ValueError):
                winner(panel, self.authors, [], base=1, current=1)

    def test_stale_base(self):
        self.assertIsNone(self.decide("AAAAA", current=2))
