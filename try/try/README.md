# Fire Detection Computer Vision Project

This project aims to develop a fire detection system using computer vision techniques. The system processes images and video streams to identify the presence of fire, leveraging deep learning models for accurate detection.

## Project Structure

```
try
├── src
│   ├── detection.py        # Main logic for fire detection
│   ├── preprocessing.py     # Image preprocessing functions
│   ├── utils.py            # Utility functions
│   └── models
│       └── fire_detector.py # Fire detection model architecture
├── data
│   ├── train               # Training data
│   └── test                # Test data
├── notebooks
│   └── model_development.ipynb # Jupyter notebook for model development
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
└── main.py                 # Entry point for the application
```

## Installation

To set up the project, clone the repository and install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

1. Prepare your dataset by placing training images in the `data/train` directory and test images in the `data/test` directory.
2. Run the main application:

```bash
python main.py
```

3. For model development and experimentation, use the Jupyter notebook located in the `notebooks` directory.

## Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue for any suggestions or improvements.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.