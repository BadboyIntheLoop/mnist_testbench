# MNIST Testbench Generator

This project downloads the MNIST dataset and generates testbench files containing binary pixel arrays suitable for hardware testing or machine learning applications.

## Features

- Downloads the full MNIST dataset (60,000 training + 10,000 test images)
- Resizes images from 28×28 to 10×10 pixels
- Converts pixel values to binary (0 or 1)
- Flattens images into 1D arrays (100 elements)
- Generates individual testbench files with labels

## Requirements

- Python 3.x
- PyTorch
- torchvision
- numpy

## Installation

Install the required packages:

```bash
pip install torch torchvision numpy
```

## Usage

### Step 1: Download MNIST Dataset

First, download the MNIST dataset to the current directory:

```bash
python3 download_mnist.py
```

This will download:
- 60,000 training images
- 10,000 test images

The dataset will be stored in the `MNIST/` folder.

### Step 2: Generate Testbench Files

Run the testbench generator:

```bash
python3 generate_testbench.py
```

You'll be prompted with options:

```
How many images do you want to extract?
1. All images (60000 train + 10000 test)
2. Custom number from train set
3. Custom number from test set
4. Custom number from both sets
Enter choice (1-4):
```

#### Option 1: Generate All Images (Recommended)

To generate all 70,000 testbench files:

```bash
echo "1" | python3 generate_testbench.py
```

#### Option 2: Generate Custom Number from Training Set

To generate, for example, 100 training images:

```bash
echo "2
100" | python3 generate_testbench.py
```

#### Option 3: Generate Custom Number from Test Set

To generate, for example, 50 test images:

```bash
echo "3
50" | python3 generate_testbench.py
```

#### Option 4: Generate Custom Numbers from Both Sets

To generate 100 training and 50 test images:

```bash
echo "4
100
50" | python3 generate_testbench.py
```

## Output Format

### File Naming

Generated files are named with the pattern:
```
{split}_label{digit}_idx{index}.txt
```

Examples:
- `train_label5_idx0.txt` - Training image, label 5, index 0
- `test_label3_idx42.txt` - Test image, label 3, index 42

### File Structure

Each testbench file contains exactly 2 lines:

**Line 1**: 100 comma-separated binary values (0 or 1)
- Represents a 10×10 image flattened to 1D array
- Values: 0 = background (black), 1 = foreground (white)

**Line 2**: Single digit (0-9)
- The label/class of the digit in the image

### Example File Content

**train_label5_idx0.txt**:
```
0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0, 0
5
```

This represents a 10×10 binary image of the digit "5" with label "5".

## Image Processing Pipeline

1. **Load**: Original MNIST image (28×28 grayscale)
2. **Resize**: Downscale to 10×10 pixels
3. **Convert**: Normalize to 0.0-1.0 range, then scale to 0-255
4. **Binarize**: Apply threshold (0 → 0, any value > 0 → 1)
5. **Flatten**: Convert 10×10 2D array to 100-element 1D array
6. **Save**: Write to text file with label

## Output Location

All generated testbench files are saved to:
```
mnist_testbench/
```

## File Statistics

- **File size**: ~303 bytes per file
- **Total files** (all images): 70,000 files
- **Total size** (all images): ~21 MB
- **Array length**: 100 elements per image
- **Value range**: Binary (0 or 1)

## Performance

Generating all 70,000 images takes approximately 5-10 minutes depending on your system. Progress is displayed every 1,000 images processed.

## Example Usage

Quick start - generate all images:

```bash
# Download dataset
python3 download_mnist.py

# Generate all testbench files
echo "1" | python3 generate_testbench.py

# Check generated files
ls -lh mnist_testbench/*.txt | head
```

## Notes

- The binarization threshold is set to 0 (any non-zero pixel becomes 1)
- Images are resized using PyTorch's Resize transform with default interpolation
- Files are saved as plain text for easy parsing in hardware testbenches
- Each file contains exactly one image and one label

## License

This project uses the MNIST dataset, which is publicly available for research and educational purposes.
