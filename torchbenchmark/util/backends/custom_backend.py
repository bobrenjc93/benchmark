import torch
from torch._dynamo import register_backend


@register_backend
def custom_backend(gm: torch.fx.GraphModule, example_inputs):
    """
    Placeholder custom torch.compile backend for benchmarking.
    Replace the body of this function with your own compilation logic.
    Currently just returns the unmodified GraphModule (equivalent to eager).
    """
    return gm.forward
