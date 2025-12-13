# __init__.py

from .switch_path_lazy import SwitchPathLazy

NODE_CLASS_MAPPINGS = {
    "SwitchPathLazy": SwitchPathLazy,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "SwitchPathLazy": "Switch Path (Lazy)",
}

__all__ = ['NODE_CLASS_MAPPINGS', 'NODE_DISPLAY_NAME_MAPPINGS']
