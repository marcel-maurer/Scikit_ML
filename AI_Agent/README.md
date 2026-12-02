# BRUNNO Local AI Agent

BRUNNO is an experimental local AI project built around Python, llama.cpp and GGUF models. It includes local language and vision model setup, agent helpers and a PyQt5 desktop interface.

## Main UI

MainUI.py is the BRUNNO desktop interface. It includes the chat UI and local workspace integration. The interface is **100% vibe-coded with AI tools**.

Run from this directory with:

```bash
python -m pip install -r ../requirements.txt
python MainUI.py
```

Agent tasks require Docker containers and a local model server. PyQt5 is required. PyQtWebEngine and pygame are optional extras available through requirements-optional.txt.

## Current capabilities

- Local GGUF inference through llama-cpp-python
- llama.cpp server startup through Python subprocesses
- Configurable GPU layer offloading
- Retry handling for CUDA/VRAM or context creation failures
- Qwen text-model and Qwen-VL / multimodal server configuration
- OpenAI-compatible local chat endpoint integration
- External personality and memory context loading
- Helper-tool and JSON loading
- Linux desktop integration for opening local endpoints
- PyQt5 desktop interface in MainUI.py

## Structure

```text
AI_Agent/
├── AgentConfigs.py
├── Agent_Presets.py
├── Agent_tools.py
├── __init__.py
├── external_subprocess_run.py
├── init_model.py
├── MainUI.py
└── README.md
```

## Configuration and privacy

Large model files and private context files are intentionally **not** included in this public repository. Set local paths with environment variables:

```bash
export BRUNNO_HOME="$HOME/Brunno"
export LLAMA_CPP_HOME="$HOME/llama.cpp"
```

Expected model and context files are configured in AgentConfigs.py. GGUF weights, private user information, personality/memory data and credentials should remain local.

## Development status

This is an experimental project, not a finished production framework. The desktop interface and agent modules need a local environment with Docker, model weights and a working llama.cpp setup.
