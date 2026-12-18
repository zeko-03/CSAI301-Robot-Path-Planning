import unittest

from phase2.common.grid import OBSTACLE
from phase2.algorithms.game.minimax import minimax_search


class TestMinimax(unittest.TestCase):

    def test_immediate_robot_win(self):

        grid = [
            [1, 1, 1],
            [1, 1, 1],
            [1, 1, 1]
        ]

        result = minimax_search(
            grid,
            robot_start=(0, 0),
            adversary_start=(2, 2),
            goal=(0, 1),
            max_depth=1
        )

        self.assertTrue(result["success"])
        self.assertEqual(
            result["details"]["outcome"],
            "robot_reaches_goal"
        )
        self.assertEqual(
            result["details"]["chosen_action"],
            (0, 1)
        )

    def test_robot_avoids_immediate_capture(self):

        grid = [
            [1, 1, 1],
            [1, 1, 1],
            [1, 1, 1]
        ]

        result = minimax_search(
            grid,
            robot_start=(1, 0),
            adversary_start=(0, 1),
            goal=(1, 2),
            max_depth=2
        )

        self.assertEqual(
            result["details"]["chosen_action"],
            (2, 0)
        )
        self.assertEqual(
            result["details"]["outcome"],
            "depth_limit"
        )

    def test_forced_capture(self):

        grid = [
            [OBSTACLE, 1, 1],
            [1, 1, OBSTACLE]
        ]

        result = minimax_search(
            grid,
            robot_start=(1, 0),
            adversary_start=(0, 1),
            goal=(0, 2),
            max_depth=2
        )

        self.assertFalse(result["success"])
        self.assertEqual(
            result["details"]["outcome"],
            "captured"
        )

    def test_robot_already_at_goal(self):

        grid = [
            [1, 1, 1],
            [1, 1, 1],
            [1, 1, 1]
        ]

        result = minimax_search(
            grid,
            robot_start=(0, 0),
            adversary_start=(2, 2),
            goal=(0, 0),
            max_depth=2
        )

        self.assertTrue(result["success"])
        self.assertEqual(result["path"], [(0, 0)])
        self.assertEqual(result["path_cost"], 0)
        self.assertEqual(result["moves"], 0)


if __name__ == "__main__":
    unittest.main()
