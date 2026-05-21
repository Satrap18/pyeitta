from pathlib import Path
import inspect

def resolve_path(path):
    p = Path(path)

    if p.is_absolute():
        return p

    caller_frame = inspect.stack()[2]
    caller_path = Path(caller_frame.filename).parent

    return (caller_path / p).resolve()