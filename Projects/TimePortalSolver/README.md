# Time Portal Solver

A small, Blender-independent Python implementation of a grid puzzle simulation inspired by Francisco Rodríguez-Fortuño's [Chronoportals](https://frarodfo.itch.io/chronoportals). This extract contains the local prototype's rule engine and tests, not the original game's code or assets.

A probe advances across a grid. Mirrors change its direction, targets and drains absorb it, and paired portals can move it to a different cell and tick without changing its heading. The solver searches a bounded set of histories and retains trajectories consistent with the events that generated them. It handles one starting probe and at most one backward passage per history; independent extra particles and multiple returns are outside scope.

## Run the tests

From the repository root, using Python 3.10+ and no additional packages:

```bash
python -m unittest Projects.TimePortalSolver.test_rules -v
```

The ten tests cover probe movement, mirrors, walls, future and past passages, zero and signed offsets, target and drain behavior, collision with a past self, and invalid board placement.

[Rule engine](rules.py) · [Tests](test_rules.py)
