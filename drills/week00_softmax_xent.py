import torch

def softmax(logits : torch.Tensor):
    # Logits is a float tensor [B, k]
    # Returns tensor of size [B, k]
    # Softmax of each score is exp(z_i) / sum_j(exp(z_j))
    softmax_denom = torch.sum(torch.exp(logits), dim = 1, keepdim = True)
    return torch.exp(logits) / softmax_denom


def cross_entropy(logits : torch.Tensor, targets : torch.Tensor):
    # Logits is a float tensor [B, k]
    # Targets is correct class, integer tensor [B]
    # Returns a single number of batch loss (average in each row across B samples), 0-tensor
    logits_cross_entropy = torch.zeros(1)
    print(targets.size(dim = 0))
    for i in range(0, targets.size(dim = 0)):
        logits_cross_entropy = logits_cross_entropy - torch.log(logits[i, targets[i]])
    print(logits_cross_entropy)

if __name__ == "__main__":
    # Test against random numbers
    shape = (4,5)
    x = torch.rand(shape)
    x_softmax = softmax(x)
    print(x_softmax)

    targets = torch.ones(4, dtype = int)
    y = cross_entropy(x_softmax, targets)
