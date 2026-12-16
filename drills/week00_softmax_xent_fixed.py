import torch

def softmax(logits : torch.Tensor):
    # Logits is a float tensor [B, k]
    # Returns tensor of size [B, k]
    # Softmax of each score is exp(z_i) / sum_j(exp(z_j))
    # Shift all logits by a constant (max value) to prevent inf from torch.exp(BIG_NUMBER)
    return torch.exp(log_softmax(logits))

def log_softmax(logits : torch.Tensor):
    # Logits is a float tensor [B, k]
    # Returns tensor of size [B, k]
    # Log softmax of each score is (z_i - m) / log(sum_j(exp(z_j - m)))
    # Shift all logits by a constant (max value) to prevent inf from torch.exp(BIG_NUMBER)
    shift_constants, _ = torch.max(logits, dim = -1, keepdim = True)
    shifted_logits = logits - shift_constants
    softmax_denom = torch.sum(torch.exp(shifted_logits), dim = -1, keepdim = True)
    return shifted_logits - torch.log(softmax_denom)

def cross_entropy(logits : torch.Tensor, targets : torch.Tensor):
    # Logits is a float tensor [B, k]
    # Targets is correct class, integer tensor [B]
    # Returns a single number of batch loss (average in each row across B samples), 0-tensor
    log_probs = log_softmax(logits)
    row_tensor = torch.arange(log_probs.size(dim = 0))
    cross_entropy = -(log_probs[row_tensor, targets])
    return torch.mean(cross_entropy)

if __name__ == "__main__":
    # Test against random numbers
    shape = (4,5)
    x = torch.randn(shape)
    x_softmax = softmax(x)
    print(x_softmax)

    targets = torch.ones(4, dtype = int)
    y = cross_entropy(x, targets)
    print(y)
