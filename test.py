import torch

# Check if CUDA is available
if torch.cuda.is_available():
    # Print the CUDA version
    print(torch.version.cuda)
else:
    print("CUDA is not available on your system.")
