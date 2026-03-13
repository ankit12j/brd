# brd

Notebooks and workflows that use shared utilities from the **cubes** repo.

## Connecting to Databricks

1. In your Databricks workspace: **Repos** → **Add Repo**.
2. Add both repos:
   - **cubes**: `https://github.com/ankit12j/cubes` (shared `common_utils`)
   - **brd**: `https://github.com/ankit12j/brd` (this repo)
3. Clone each repo into your Repos folder (e.g. `/Repos/<your-username>/cubes` and `/Repos/<your-username>/brd`).

## Using common_utils from cubes

In any brd notebook:

1. Set the path to the cloned **cubes** repo. If both repos are under the same Repos folder:

```python
import sys, os
# Use the path where cubes is cloned in Repos
sys.path.insert(0, "/Repos/<your-username>/cubes")  # or your actual path
from src.utils.common_utils import safe_divide, chunk_list, normalize_string
```

2. Or set the repo path via an environment variable or widget so you don’t hardcode it:

```python
import sys, os
cubes_path = os.environ.get("CUBES_REPO_PATH", "/Repos/cubes")
sys.path.insert(0, cubes_path)
from src.utils.common_utils import safe_divide, chunk_list, normalize_string
```

See **notebooks/example_common_utils** for a full example.

## Project structure

```
brd/
├── notebooks/
│   └── example_common_utils.py   # Example using common_utils from cubes
└── README.md
```

## GitHub

- Repo: https://github.com/ankit12j/brd  
- Shared utils: https://github.com/ankit12j/cubes
