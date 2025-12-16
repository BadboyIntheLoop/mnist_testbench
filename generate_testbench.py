import numpy as np
from torchvision import datasets
from torchvision.transforms import ToTensor, Resize, Compose
import os

# Load MNIST dataset with resizing to 10x10
print('Loading MNIST dataset...')
transform = Compose([
    Resize((10, 10)),
    ToTensor()
])

train_dataset = datasets.MNIST(
    root='.',
    train=True,
    download=False,
    transform=transform
)

test_dataset = datasets.MNIST(
    root='.',
    train=False,
    download=False,
    transform=transform
)

# Create output folder
output_dir = 'mnist_testbench'
os.makedirs(output_dir, exist_ok=True)

# Function to save image as 1D binary array
def save_image_as_testbench(image_tensor, label, index, split='train'):
    # Convert tensor to numpy array and remove channel dimension
    # Shape: (1, 10, 10) -> (10, 10)
    # Convert from [0.0, 1.0] to [0, 255] integer range
    image_array = (image_tensor.squeeze().numpy() * 255).astype(np.uint8)

    # Booleanize: 0 stays 0, any value > 0 becomes 1
    binary_array = (image_array > 0).astype(np.uint8)

    # Flatten to 1D array (10*10 = 100 elements)
    flattened = binary_array.flatten()

    # Create filename with label and index
    filename = f'{output_dir}/{split}_label{label}_idx{index}.txt'

    # Save as text file with 1D binary array format
    with open(filename, 'w') as f:
        # Write the flattened binary array
        # f.write('[')
        for i, pixel in enumerate(flattened):
            f.write(f'{int(pixel)}')
            if i < len(flattened) - 1:
                f.write(', ')
        f.write('\n')

        # Write the label on the next line
        f.write(f'{label}\n')

# Ask user how many images to extract
print('\nHow many images do you want to extract?')
print('1. All images (60000 train + 10000 test)')
print('2. Custom number from train set')
print('3. Custom number from test set')
print('4. Custom number from both sets')

choice = input('Enter choice (1-4): ')

if choice == '1':
    # Extract all images
    print('\nExtracting all training images...')
    for idx, (image, label) in enumerate(train_dataset):
        save_image_as_testbench(image, label, idx, 'train')
        if (idx + 1) % 1000 == 0:
            print(f'  Processed {idx + 1}/60000 training images')

    print('\nExtracting all test images...')
    for idx, (image, label) in enumerate(test_dataset):
        save_image_as_testbench(image, label, idx, 'test')
        if (idx + 1) % 1000 == 0:
            print(f'  Processed {idx + 1}/10000 test images')

    print(f'\nDone! Generated 70000 testbench files in {output_dir}/')

elif choice == '2':
    num_train = int(input('Enter number of training images to extract: '))
    num_train = min(num_train, len(train_dataset))

    print(f'\nExtracting {num_train} training images...')
    for idx in range(num_train):
        image, label = train_dataset[idx]
        save_image_as_testbench(image, label, idx, 'train')
        if (idx + 1) % 100 == 0:
            print(f'  Processed {idx + 1}/{num_train} images')

    print(f'\nDone! Generated {num_train} testbench files in {output_dir}/')

elif choice == '3':
    num_test = int(input('Enter number of test images to extract: '))
    num_test = min(num_test, len(test_dataset))

    print(f'\nExtracting {num_test} test images...')
    for idx in range(num_test):
        image, label = test_dataset[idx]
        save_image_as_testbench(image, label, idx, 'test')
        if (idx + 1) % 100 == 0:
            print(f'  Processed {idx + 1}/{num_test} images')

    print(f'\nDone! Generated {num_test} testbench files in {output_dir}/')

elif choice == '4':
    num_train = int(input('Enter number of training images to extract: '))
    num_train = min(num_train, len(train_dataset))

    num_test = int(input('Enter number of test images to extract: '))
    num_test = min(num_test, len(test_dataset))

    print(f'\nExtracting {num_train} training images...')
    for idx in range(num_train):
        image, label = train_dataset[idx]
        save_image_as_testbench(image, label, idx, 'train')
        if (idx + 1) % 100 == 0:
            print(f'  Processed {idx + 1}/{num_train} training images')

    print(f'\nExtracting {num_test} test images...')
    for idx in range(num_test):
        image, label = test_dataset[idx]
        save_image_as_testbench(image, label, idx, 'test')
        if (idx + 1) % 100 == 0:
            print(f'  Processed {idx + 1}/{num_test} test images')

    print(f'\nDone! Generated {num_train + num_test} testbench files in {output_dir}/')

else:
    print('Invalid choice!')
