import math

import torch
import torch.nn.functional as F

from week00_softmax_xent_fixed import cross_entropy, softmax

torch.manual_seed(0)
B, K = 4, 5


def test_softmax_matches_torch():
    logits = torch.randn(B, K)
    assert torch.allclose(softmax(logits), torch.softmax(logits, dim=-1), atol=1e-6)


def test_softmax_shape_and_rows_sum_to_one():
    logits = torch.randn(B, K)
    p = softmax(logits)
    assert p.shape == (B, K)
    assert (p >= 0).all()
    assert torch.allclose(p.sum(dim=-1), torch.ones(B), atol=1e-6)


def test_softmax_worked_example():
    p = softmax(torch.tensor([[2.0, 1.0, 0.1]]))
    assert torch.allclose(p, torch.tensor([[0.659, 0.242, 0.099]]), atol=1e-3)


def test_cross_entropy_matches_torch():
    logits = torch.randn(B, K)
    targets = torch.randint(0, K, (B,))
    assert torch.allclose(cross_entropy(logits, targets), F.cross_entropy(logits, targets), atol=1e-6)


def test_cross_entropy_is_scalar():
    loss = cross_entropy(torch.randn(B, K), torch.randint(0, K, (B,)))
    assert loss.dim() == 0


def test_cross_entropy_worked_example():
    logits = torch.tensor([[2.0, 1.0, 0.1], [0.5, 2.5, 0.3]])
    targets = torch.tensor([0, 1])
    assert abs(cross_entropy(logits, targets).item() - 0.3186) < 1e-3


def test_uniform_logits_give_log_k():
    logits = torch.zeros(B, K)
    targets = torch.randint(0, K, (B,))
    assert abs(cross_entropy(logits, targets).item() - math.log(K)) < 1e-6


def test_large_logits_are_stable():
    logits = torch.tensor([[1000.0, 1001.0, 1002.0], [-1000.0, 0.0, 1000.0]])
    targets = torch.tensor([2, 0])
    p = softmax(logits)
    loss = cross_entropy(logits, targets)
    assert torch.isfinite(p).all()
    assert torch.isfinite(loss)
    assert torch.allclose(p, torch.softmax(logits, dim=-1), atol=1e-6)
    assert torch.allclose(loss, F.cross_entropy(logits, targets), atol=1e-4)


def test_inputs_not_modified():
    logits = torch.randn(B, K)
    targets = torch.randint(0, K, (B,))
    before = logits.clone()
    softmax(logits)
    cross_entropy(logits, targets)
    assert torch.equal(logits, before)