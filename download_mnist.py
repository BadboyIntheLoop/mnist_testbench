import torch
from torchvision import datasets
from torchvision.transforms import ToTensor

# Download MNIST dataset to current directory
print('Downloading MNIST training dataset...')
train_dataset = datasets.MNIST(
    root='.',
    train=True,
    download=True,
    transform=ToTensor()
)

print('Downloading MNIST test dataset...')
test_dataset = datasets.MNIST(
    root='.',
    train=False,
    download=True,
    transform=ToTensor()
)

print(f'\nDataset downloaded successfully!')
print(f'Training samples: {len(train_dataset)}')
print(f'Test samples: {len(test_dataset)}')
