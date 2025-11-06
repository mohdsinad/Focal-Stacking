# Focal Stacking using Laplacian Pyramids

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A powerful command-line utility for generating a fully-focused image from a series of images taken at different focus points (focal stacking).

---

## 🚀 Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/mohdsinad/Focal-Stacking.git
    cd Focal-Stacking
    ```

2.  **Install dependencies and the package:**
    It is recommended to use a virtual environment.
    ```bash
    # Create and activate a virtual environment (optional but recommended)
    python -m venv venv
    source venv/bin/activate

    # Install the package
    pip install .
    ```
    This will install the necessary libraries from `requirements.txt` and make the `focus-stack` command available in your terminal.

## Basic Usage

The tool is run from the command line. You must provide the source directory (SRC_DIR) containing the images. 

```bash
focus-stack images/  #stacks images in the images/ folder, using the Pyramid fusion method (default)
```

## Advanced Usage (Best-Pixel Strategies)
For the non-pyramid methods (max or average), you must explicitly define the choice and the energy function (laplacian is default).

| Parameter             | Default    | Choices                              | Description                                        |
| --------------------- | ---------- | ------------------------------------ | :------------------------------------------------: |
| `-c / --choice`       | `pyramid`  | `pyramid`, `max`, `average`          | Best-pixel selection strategy.                     |
| `-e / --energy`       | `laplacian`| `laplacian`, `sobel`                 | Focus measure used to generate energy map.         |
| `-k / --kernel`       | 5          | Integer                              | Kernel size for Laplacian/Sobel energy calculation.|
| `-s / --smooth`       | 32         | Integer                              | Bilateral filter size to smooth the energy map (not used for pyramid). |

## ⚙️ Core Logic

The core function is stack_focus:

```bash
def stack_focus(
    images,
    choice = CHOICE_PYRAMID,
    energy = ENERGY_LAPLACIAN,
    pyramid_min_size = 32,
    kernel_size = 5,
    blur_size = 5,
    smooth_size = 32
):
    # ... implementation ...
```

This function first aligns the input images, then either performs pyramid fusion or calculates an energy map (Sobel or Laplacian) to determine the focus for each pixel before blending the layers.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.