"""One independent rule test per Chronoportals asset."""

import unittest

from .rules import Piece, solve


class ChrRules(unittest.TestCase):
    def trace(self, *pieces, delay=12):
        return solve(12, 9, pieces, delay=delay, horizon=40)[0]

    def test_probe_heading(self):
        track = self.trace(Piece('PROBE', (0, 0), 1)).tracks['Sonde']
        self.assertEqual(track[:3], ((0, (0, 0)), (1, (0, 1)), (2, (0, 2))))

    def test_mirror_both_orientations(self):
        for rotation, dest in ((0, (3, 5)), (1, (3, 1))):
            h = self.trace(Piece('PROBE', (1, 3)), Piece('MIRROR', (3, 3), rotation), Piece('TARGET', dest))
            self.assertTrue(h.reaches_target)
            self.assertIn((2, 'MIRROR', (3, 3), 'Sonde'), h.events)

    def test_wall_reflects(self):
        h = self.trace(Piece('PROBE', (3, 2)), Piece('WALL', (5, 2)), Piece('TARGET', (1, 2)))
        self.assertIn((2, 'WALL', (5, 2), 'Sonde'), h.events)
        self.assertTrue(h.reaches_target)

    def test_portal_a_sends_to_future(self):
        h = self.trace(Piece('PROBE', (1, 1)), Piece('PORTAL_A', (3, 1)),
                       Piece('PORTAL_B', (1, 3)), Piece('TARGET', (3, 3)), delay=6)
        self.assertIn((2, 'FUTURE', (3, 1), 'Sonde'), h.events)
        self.assertIn((8, (1, 3)), h.tracks['Sonde'])
        self.assertIn((10, 'TARGET', (3, 3), 'Sonde'), h.events)

    def test_portal_b_requires_matching_earlier_arrival(self):
        h = self.trace(Piece('PROBE', (1, 2)), Piece('PORTAL_B', (6, 2)), Piece('PORTAL_A', (1, 4)),
                       Piece('MIRROR', (4, 4)), Piece('TARGET', (4, 6)))
        self.assertTrue(h.retro and h.reaches_target)
        self.assertIn((-7, (1, 4)), h.tracks['Älteres Ich'])
        self.assertIn((5, 'PAST', (6, 2), 'Sonde'), h.events)
        # With one arrival required to spawn yet no matching passage within the
        # retained search window, don't invent a past result.
        histories = solve(12, 9, [Piece('PROBE', (1, 2)), Piece('PORTAL_B', (6, 2)),
                                  Piece('PORTAL_A', (1, 4))], delay=30, horizon=8)
        self.assertEqual(histories, [])

    def test_target_absorbs(self):
        h = self.trace(Piece('PROBE', (1, 2)), Piece('TARGET', (4, 2)))
        self.assertEqual(h.tracks['Sonde'][-1], (3, (4, 2)))
        self.assertTrue(h.reaches_target)

    def test_signed_and_zero_portal_offset(self):
        pieces = [Piece('PROBE', (1, 2)), Piece('PORTAL_A', (6, 2)), Piece('PORTAL_B', (1, 4)),
                  Piece('TARGET', (4, 4))]
        zero = self.trace(*pieces, delay=0)
        self.assertIn((5, 'TELEPORT', (1, 4), 'Sonde'), zero.events)
        self.assertIn((8, 'TARGET', (4, 4), 'Sonde'), zero.events)
        self.assertFalse(zero.retro)
        past = self.trace(*pieces, delay=-3)
        self.assertTrue(past.retro)
        self.assertIn((2, 'PORTAL_B', (1, 4), 'Älteres Ich'), past.events)
        self.assertIn((5, 'TARGET', (4, 4), 'Älteres Ich'), past.events)
        future = self.trace(*pieces, delay=3)
        self.assertIn((11, 'TARGET', (4, 4), 'Sonde'), future.events)

    def test_drain_absorbs_without_a_hit(self):
        h = self.trace(Piece('PROBE', (1, 2)), Piece('DRAIN', (3, 2)), Piece('TARGET', (5, 2)))
        self.assertIn((2, 'DRAIN', (3, 2), 'Sonde'), h.events)
        self.assertEqual(h.tracks['Sonde'][-1], (2, (3, 2)))
        self.assertFalse(h.reaches_target)

    def test_self_collision_and_two_consistent_histories(self):
        histories = solve(12, 9, [
            Piece('PROBE', (1, 2)), Piece('PORTAL_A', (8, 1)), Piece('PORTAL_B', (7, 4)),
            Piece('MIRROR', (9, 1)), Piece('MIRROR', (9, 2), 1),
            Piece('MIRROR', (4, 4)), Piece('TARGET', (4, 1)),
        ])
        self.assertEqual(len(histories), 2)
        retro, future = histories
        self.assertTrue(retro.retro and retro.reaches_target)
        self.assertIn((3, 'COLLISION', (4, 2), ''), retro.events)
        self.assertFalse(future.retro)
        self.assertTrue(future.reaches_target)

    def test_board_overlap_rejected(self):
        with self.assertRaises(ValueError):
            self.trace(Piece('PROBE', (1, 2)), Piece('TARGET', (1, 2)))


if __name__ == '__main__':
    unittest.main()
