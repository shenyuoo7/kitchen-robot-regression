import unittest

from scene_regression import compare_runs


class SceneRegressionTest(unittest.TestCase):
    def row(self, seed, success, video=None):
        return {
            "env_name": "PickPlaceCounterToCabinet", "layout_id": 11, "style_id": 14,
            "seed": seed, "step_budget": 300, "success": success, "video": video,
        }

    def test_finds_regression_and_replay_key(self):
        result = compare_runs([self.row(7, True), self.row(8, False)],
                              [self.row(8, True), self.row(7, False, "replays/7.mp4")])
        group = result[0]
        self.assertEqual((group["n"], group["baseline_success"], group["candidate_success"]), (2, 1, 1))
        self.assertEqual(group["regressions"], [{"seed": 7, "video": "replays/7.mp4"}])
        self.assertEqual(group["improvements"], [8])

    def test_rejects_missing_or_duplicate_pair(self):
        with self.assertRaises(ValueError):
            compare_runs([self.row(7, True)], [self.row(8, False)])
        with self.assertRaises(ValueError):
            compare_runs([self.row(7, True), self.row(7, True)], [self.row(7, False)])
