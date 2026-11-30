# 3DPrimeAgent

A reinforcement-learning prototype for controlling a 3D application or game from visual state and discrete actions.

## Approach

The current project explores the building blocks of a value-based agent:

- PyTorch networks with value and action-advantage outputs, following a dueling DQN-style design.
- Epsilon-greedy action selection.
- Experience replay and a periodically updated target network.
- A custom environment concept that captures the screen and maps actions to keyboard controls.

## Current status

This is an experimental prototype, not a ready-to-run agent. The shared source has unfinished integration points: the environment's `step()` and `reset()` methods are placeholders, some imported modules are not present in the project folder, and the training/configuration interfaces still need to be made consistent.

## Next steps

1. Define a stable observation, action, reward and termination interface for the environment.
2. Connect screen capture and controls to that interface.
3. Consolidate the replay buffer, network, agent and configuration modules.
4. Add a small reproducible training example and document its requirements.

This project is part of my practical work with Python, PyTorch and reinforcement learning.
