[简体中文](../zh-CN/installation.md) | English

# Installation

Clone the repository, then sync dependencies with uv:

```bash
git clone <repository-url> muse-xianyu-operator
cd muse-xianyu-operator
uv sync --extra dev
```

Run the CLI through uv:

```bash
uv run muse-xy --help
uv run muse-xy init
uv run muse-xy doctor
```

`init` creates the SQLite database (default `data/operator.db`, see [Configuration](configuration.md)). `doctor` prints the database path, the emergency-stop state, and the detected capability of each adapter. No account credentials are needed for the local workflow.
