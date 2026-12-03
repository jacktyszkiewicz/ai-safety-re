"""Smoke tests: confirm the environment is set up. These are not ML exercises."""


def test_torch_imports():
    import torch

    x = torch.randn(2, 3)
    assert x.shape == (2, 3)


def test_einops_imports():
    import torch
    from einops import rearrange

    x = torch.zeros(4, 6)
    assert rearrange(x, "a (b c) -> a b c", b=2).shape == (4, 2, 3)


def test_report_device():
    import torch

    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"\nPyTorch {torch.__version__} running on: {device}")
