from typing_extensions import override
from comfy_api.latest import ComfyExtension

WEB_DIRECTORY = "./web"


class DA3Extension(ComfyExtension):
    @override
    async def get_node_list(self):
        from .nodes import NODE_CLASSES
        # Floyo: DA3_SavePointCloud is blocked on Floyo, so it is left out of this pack's node list.
        return [node for node in NODE_CLASSES if node.__name__ != "DA3_SavePointCloud"]


async def comfy_entrypoint():
    return DA3Extension()
