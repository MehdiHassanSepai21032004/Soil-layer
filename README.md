# P Lake Sediment Lithology Visualization

## Overview

This repository contains a Python-based script for generating a sediment lithology (litholog) diagram for P Lake using **Matplotlib** and **Pandas**.

The script visualizes the vertical distribution of sedimentary lithological units across a 0–100 cm sediment profile. Each sediment layer is represented using a combination of distinct colours and hatch patterns, allowing different lithological characteristics to be identified and interpreted clearly.

The resulting figure is suitable for sedimentological studies, palaeoenvironmental research, lake sediment investigations, and scientific publications.

## Features

- **Stratigraphic visualization:** Represents sediment layers according to their upper and lower depth boundaries.
- **Lithological classification:** Displays sediment descriptions, including Peaty Clay, Silty Peat, Clay, Sandy Clay, Silty Sand, Fine Sand, and Sand.
- **Colour differentiation:** Uses individual colour codes to distinguish lithological units.
- **Hatch patterns:** Applies different Matplotlib hatch patterns to improve visual differentiation.
- **Depth-oriented plotting:** Displays sediment depth along the vertical axis, increasing downward.
- **High-resolution export:** Saves the lithology diagram as a 1200 DPI PNG image.
- **Customizable design:** Allows modification of sediment depths, lithological descriptions, colours, hatch patterns, and figure dimensions.

## Repository Structure

```text
P-Lake-Lithology/
│
├── P lake(1).py       # Python script for lithology visualization
├── P Lake.png         # Generated lithology diagram
└── README.md          # Project documentation
```

## Requirements

The script requires Python 3 and the following Python libraries:

- Matplotlib
- Pandas

## Installation

Clone this repository:

```bash
git clone https://github.com/USERNAME/REPOSITORY-NAME.git
```

Navigate to the project directory:

```bash
cd REPOSITORY-NAME
```

Install the required dependencies:

```bash
pip install matplotlib pandas
```

## Usage

Run the Python script using:

```bash
python "P lake(1).py"
```

The script will:

1. Load the sediment depth and lithological information.
2. Create a stratigraphic lithology diagram.
3. Assign colours and hatch patterns to sediment layers.
4. Add lithological labels and depth information.
5. Export the figure as a high-resolution PNG image.
6. Display the generated figure.

## Sediment Lithological Data

The current script represents ten sediment intervals across a 0–100 cm sediment profile.

| Depth Interval (cm) | Lithology |
|:---:|:---|
| 0–10 | Peaty Clay |
| 10–20 | Silty Peat |
| 20–30 | Clay |
| 30–40 | Clay |
| 40–50 | Clay |
| 50–60 | Sandy Clay |
| 60–70 | Silty Sand |
| 70–80 | Fine Sand |
| 80–90 | Sand |
| 90–100 | Sand |

## Customization

The lithological information can be modified directly within the `data` list:

```python
data = [
    (0, 10, "Peaty Clay"),
    (10, 20, "Silty Peat"),
    (20, 30, "Clay"),
    (30, 40, "Clay"),
]
```

Different colours can be assigned using hexadecimal colour codes:

```python
colors = [
    "#111111",
    "#5a5a5a",
    "#808080",
    "#b5b080"
]
```

Hatch patterns can also be customized using Matplotlib-supported hatch symbols:

```python
hatches = [
    "....",
    "-",
    "-.",
    "----"
]
```

The figure size, text size, depth axis, and export resolution can be adjusted according to research and publication requirements.

## Output

The generated figure is saved as:

```text
P Lake.png
```

**Export specifications:**
- File format: PNG
- Resolution: 1200 DPI
- Figure dimensions: 4 × 8 inches (before tight bounding-box adjustment)
- Visualization: Vertical sediment lithology diagram

## Applications

This script can be used for:

- Lake sediment stratigraphic characterization.
- Lithological profile visualization.
- Palaeolimnological and palaeoenvironmental research.
- Sediment core documentation.
- Preparation of lithology figures for research articles, reports, and scientific publications.

## Author

Developed for sediment lithology visualization and palaeoenvironmental research using Python.

## License

This project is available for academic and research purposes. A specific open-source license has not yet been assigned. Please add a `LICENSE` file before redistributing the repository under an open-source license.

## Acknowledgements

This visualization was developed using the Python scientific computing ecosystem, particularly Matplotlib and Pandas.
