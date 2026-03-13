# Databricks notebook source
# MAGIC %md
# MAGIC # Using common_utils from cubes repo
# MAGIC
# MAGIC This notebook shows how to import and use the shared `common_utils` from the **cubes** repo when both repos are connected to your Databricks workspace via Repos.

# COMMAND ----------

# Add the cubes repo to the Python path.
# When both repos are in Databricks Repos under the same folder (e.g. /Repos/<you>/cubes and .../brd),
# the sibling path is used. Otherwise set CUBES_REPO_PATH in cluster env or use the path that matches your workspace.
import sys
import os

def _find_cubes_path():
    # 1. Explicit path (set CUBES_REPO_PATH on cluster or in workflow)
    env_path = os.environ.get("CUBES_REPO_PATH")
    if env_path and os.path.exists(env_path):
        return env_path
    # 2. Sibling repo when both are under same Repos parent (e.g. /Repos/<user>/cubes and .../brd)
    try:
        cwd = os.getcwd()
        parent = os.path.dirname(cwd)  # brd repo root -> parent; or notebooks dir -> brd root
        if os.path.basename(parent) == "notebooks":
            parent = os.path.dirname(parent)
        sibling = os.path.join(os.path.dirname(parent), "cubes")
        if os.path.exists(sibling) and os.path.isdir(sibling):
            return sibling
    except Exception:
        pass
    # 3. Default Repos path (adjust if your workspace uses a different path)
    return "/Workspace/Repos/cubes"

cubes_path = _find_cubes_path()
if cubes_path not in sys.path:
    sys.path.insert(0, cubes_path)

# COMMAND ----------

from src.utils.common_utils import safe_divide, chunk_list, normalize_string

# COMMAND ----------

# MAGIC %md
# MAGIC ## safe_divide

# COMMAND ----------

print(safe_divide(100, 5))   # 20.0
print(safe_divide(10, 0))   # 0.0 (default)
print(safe_divide(10, 0, default=99.0))  # 99.0

# COMMAND ----------

# MAGIC %md
# MAGIC ## chunk_list

# COMMAND ----------

items = list(range(10))
print(chunk_list(items, 3))
# [[0, 1, 2], [3, 4, 5], [6, 7, 8], [9]]

# COMMAND ----------

# MAGIC %md
# MAGIC ## normalize_string

# COMMAND ----------

print(normalize_string("  Hello World  "))
print(normalize_string("  Hello World  ", lower=False))

# COMMAND ----------

# MAGIC %md
# MAGIC You can add more cells and use these utilities in your own logic.
