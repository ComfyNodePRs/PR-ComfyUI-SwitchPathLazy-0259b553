# __init__.py

from .switch_path_lazy import NODE_CLASS_MAPPINGS as LazyMappings, NODE_DISPLAY_NAME_MAPPINGS as LazyDisplay
from .switch_path_rev import NODE_CLASS_MAPPINGS as RevMappings, NODE_DISPLAY_NAME_MAPPINGS as RevDisplay

# Fusionne tous les mappings
NODE_CLASS_MAPPINGS = {**LazyMappings, **RevMappings}
NODE_DISPLAY_NAME_MAPPINGS = {**LazyDisplay, **RevDisplay}

__all__ = ['NODE_CLASS_MAPPINGS', 'NODE_DISPLAY_NAME_MAPPINGS']
