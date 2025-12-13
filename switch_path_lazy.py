# switch_path_lazy.py

from server import PromptServer

class AnyType(str):
    def __ne__(self, __value: object) -> bool:
        return False
    def __eq__(self, __value: object) -> bool:
        return True
    def __str__(self):
        return "*"

ANY_TYPE = AnyType("*")


class SwitchPathLazy:

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "state": ("BOOLEAN", {"default": False}),
                "on_true": (ANY_TYPE, {"lazy": True}),
                "on_false": (ANY_TYPE, {"lazy": True}),
            },
            "optional": {
                "mute_on_true_id": ("STRING", {"default": "", "multiline": False, "tooltip": "Node ID à mute quand state=True (ex: Ollama Generate)"}),
                "mute_on_false_id": ("STRING", {"default": "", "multiline": False, "tooltip": "Node ID à mute quand state=False"}),
            },
            "hidden": {"unique_id": "UNIQUE_ID"},
        }

    RETURN_TYPES = (ANY_TYPE,)
    RETURN_NAMES = ("output",)
    FUNCTION = "execute"
    CATEGORY = "flow control"

    def check_lazy_status(self, state, on_true=None, on_false=None, **kwargs):
        if state:
            return ["on_true"]
        else:
            return ["on_false"]

    def execute(self, state, on_true=None, on_false=None, 
                mute_on_true_id="", mute_on_false_id="", unique_id=None, **kwargs):
        
        active = on_true if state else on_false
        inactive = on_false if state else on_true

        # --- Mute la branche inactive via Impact Pack's Set Mute State mechanism ---
        # On envoie les commandes pour mute/unmute les nodes cibles
        if unique_id:
            try:
                # Mute le node de la branche inactive
                inactive_id = mute_on_true_id if state else mute_on_false_id
                if inactive_id.strip():
                    PromptServer.instance.send_sync("impact-set-node-mode", {
                        "node_id": int(inactive_id.strip()),
                        "mode": "mute"  # ou "bypass" si tu préfères bypass
                    })

                # Assure que le node actif est unmuted (au cas où)
                active_id = mute_on_false_id if state else mute_on_true_id
                if active_id.strip():
                    PromptServer.instance.send_sync("impact-set-node-mode", {
                        "node_id": int(active_id.strip()),
                        "mode": "always"
                    })

                # Affichage info
                html_text = (
                    f"<b style='color:white;'>State:</b> <b style='color:#a0ffa0;'>{str(state).upper()}</b><br>"
                    f"<b style='color:white;'>Active Path:</b> <b style='color:#a0ffa0;'>{'on_true' if state else 'on_false'}</b><br>"
                    f"<b style='color:white;'>Muted ID:</b> {inactive_id or 'none'}"
                )
                PromptServer.instance.send_progress_text(html_text, unique_id)
            except Exception as e:
                pass  # Si Impact Pack pas installé, silent fail

        return (active,)


NODE_CLASS_MAPPINGS = {"SwitchPathLazy": SwitchPathLazy}
NODE_DISPLAY_NAME_MAPPINGS = {"SwitchPathLazy": "Switch Path (Lazy + Auto Mute via Impact)"}
__all__ = ['NODE_CLASS_MAPPINGS', 'NODE_DISPLAY_NAME_MAPPINGS']
