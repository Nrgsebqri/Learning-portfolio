"""Data science toolbox check: what is installed in this Python."""
import importlib.util
for pkg in ["numpy","pandas","matplotlib","sklearn","jupyter","git"]:
    print(pkg, "available" if importlib.util.find_spec(pkg) else "not installed")
