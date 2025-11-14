# Advanced Drone-Based Weed Detection Using Feature-Enriched Deep Learning Approach

This repository contains the code and dataset used in our paper:

**"Advanced Drone-Based Weed Detection Using Feature-Enriched Deep Learning Approach"**  
Published in *Knowledge-Based Systems*, Elsevier, 2024  
📄 [DOI Link](https://doi.org/10.1016/j.knosys.2024.112655)

---

## 🚀 Overview

This research addresses the challenge of weed identification in agriculture using drone-based imagery and a customized deep learning model. Our approach introduces:

- Modified backbone, neck, and head architecture
- **Ghost Convolution**, **BottleNeckCSP**, and **Efficient Channel Attention (ECA)** layers
- A purpose-built dataset for training and evaluation

These enhancements significantly improve weed detection performance in real-time agricultural environments. The model outperforms baseline architectures like YOLOv10 and RT-DETR.

---

## 📋 Table of Contents

- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Dataset Setup](#dataset-setup)
- [Quick Start](#quick-start)
- [Training](#training)
- [Inference/Detection](#inferencedetection)
- [Web Application](#web-application)
- [Model Evaluation](#model-evaluation)
- [Project Structure](#project-structure)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)

---

## ⚙️ Prerequisites

Before starting, ensure you have the following installed:

- **Python 3.8+** (Recommended: Python 3.9 or 3.10)
- **Git**
- **CUDA-capable GPU** (Optional but recommended for faster training)
- **CUDA Toolkit 11.8+** and **cuDNN** (if using GPU)

---

## 🛠️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Rehman1995/AgriWeedDetection.git
cd AgriWeedDetection
```

### 2. Create Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies

```bash
# Install required packages
pip install -r requirements.txt
```

### 4. Download Pre-trained Weights

```bash
# Download YOLOv5s pre-trained weights (if not already present)
python -c "import torch; torch.hub.download_url_to_file('https://github.com/ultralytics/yolov5/releases/download/v7.0/yolov5s.pt', 'yolov5s.pt')"
```

---

## 📁 Dataset Setup

### Option 1: Download from Google Drive

Download the dataset from our Google Drive:  
📥 [Google Drive – Dataset](https://drive.google.com/drive/folders/1s4LmaWyT2hOpbk4pm-X65qN5lNkH3K0a?usp=sharing)

### Option 2: Use Roboflow Dataset (Alternative)

The project is also configured to work with the Roboflow dataset. The dataset configuration is in `data.yaml`.

### Dataset Structure

Ensure your dataset follows this structure:
```
data_a1.v5i.yolov5pytorch/
├── data.yaml
├── train/
│   ├── images/
│   └── labels/
├── valid/
│   ├── images/
│   └── labels/
└── test/
    ├── images/
    └── labels/
```

### Configure Dataset Paths

Update the paths in `data.yaml` to match your dataset location:

```yaml
train: /path/to/your/dataset/train/images
val: /path/to/your/dataset/valid/images
test: /path/to/your/dataset/test/images

nc: 1  # number of classes
names: ['weed']  # class names
```

---

## 🚀 Quick Start

### 1. Test Installation

```bash
# Test the installation with a simple detection
python detect.py --source data_hyp/images --weights yolov5s.pt --conf 0.25
```

### 2. Run Detection on Sample Images

```bash
# Detect weeds in test images
python detect.py --source /path/to/your/images --weights yolov5s.pt --conf 0.4 --save-txt --save-conf
```

---

## 🎯 Training

### Basic Training

```bash
# Train with default settings
python train.py --data data.yaml --cfg "model yaml/yolov5s_modified.yaml" --weights yolov5s.pt --epochs 100
```

### Advanced Training Options

```bash
# Train with custom parameters
python train.py \
    --data data.yaml \
    --cfg "model yaml/yolov5s_modified.yaml" \
    --weights yolov5s.pt \
    --epochs 300 \
    --batch-size 16 \
    --img 640 \
    --device 0 \
    --name weed_detection_experiment \
    --cache
```

### Training Parameters Explanation

- `--data`: Path to dataset configuration file
- `--cfg`: Model configuration file (use modified architecture)
- `--weights`: Pre-trained weights file
- `--epochs`: Number of training epochs
- `--batch-size`: Batch size (adjust based on GPU memory)
- `--img`: Image size for training
- `--device`: GPU device ID (use 'cpu' for CPU training)
- `--name`: Experiment name for organizing results
- `--cache`: Cache images for faster training

### Monitor Training Progress

```bash
# Start TensorBoard to monitor training
tensorboard --logdir runs/train
```

Access TensorBoard at: `http://localhost:6006`

---

## 🔍 Inference/Detection

### Basic Detection

```bash
# Detect on single image
python detect.py --source path/to/image.jpg --weights runs/train/exp/weights/best.pt

# Detect on folder of images
python detect.py --source path/to/images/ --weights runs/train/exp/weights/best.pt

# Detect on video
python detect.py --source path/to/video.mp4 --weights runs/train/exp/weights/best.pt
```

### Advanced Detection Options

```bash
# Detection with custom parameters
python detect.py \
    --source path/to/images \
    --weights runs/train/exp/weights/best.pt \
    --conf 0.4 \
    --iou 0.45 \
    --img 640 \
    --save-txt \
    --save-conf \
    --save-crop \
    --name detection_results
```

### Detection Parameters

- `--source`: Input source (image, folder, video, webcam)
- `--weights`: Path to trained model weights
- `--conf`: Confidence threshold for detections
- `--iou`: IoU threshold for NMS
- `--img`: Inference image size
- `--save-txt`: Save results in YOLO format
- `--save-conf`: Save confidence scores
- `--save-crop`: Save cropped detection boxes

---

## 🌐 Web Application

### Start the Flask Web App

```bash
# Run the web application
python app.py
```

### Web App Features

- **Image Upload**: Upload drone images for weed detection
- **GPS Extraction**: Automatically extract GPS coordinates from image EXIF data
- **Real-time Detection**: Get instant weed detection results
- **Results Visualization**: View detected weeds with bounding boxes

Access the web application at: `http://localhost:5000`

### Web App Usage

1. Open your browser and go to `http://localhost:5000`
2. Upload a drone image using the interface
3. Click "Detect Weeds" to process the image
4. View the results with detected weeds and GPS coordinates (if available)

---

## 📊 Model Evaluation

### Validate Trained Model

```bash
# Validate on test set
python val.py --data data.yaml --weights runs/train/exp/weights/best.pt --img 640
```

### Comprehensive Evaluation

```bash
# Detailed evaluation with plots
python val.py \
    --data data.yaml \
    --weights runs/train/exp/weights/best.pt \
    --img 640 \
    --save-txt \
    --save-json \
    --plots \
    --name evaluation_results
```

### Test GPS Functionality

```bash
# Test GPS extraction from images
python test_gps_extraction.py

# Verify GPS data in images
python verify_gps.py
```

---

## 📁 Project Structure

```
AgriWeedDetection/
├── 📄 README.md                    # Project documentation
├── 📄 requirements.txt             # Python dependencies
├── 📄 data.yaml                    # Dataset configuration
├── 📄 train.py                     # Training script
├── 📄 detect.py                    # Inference script
├── 📄 val.py                       # Validation script
├── 📄 app.py                       # Flask web application
├── 📄 yolov5s.pt                   # Pre-trained weights
├── 📁 model yaml/                  # Model configurations
│   ├── yolov5s_modified.yaml      # Modified YOLOv5 architecture
│   └── ...
├── 📁 models/                      # Model definitions
├── 📁 utils/                       # Utility functions
├── 📁 data_hyp/                    # Dataset configurations and samples
├── 📁 runs/                        # Training and detection results
├── 📁 templates/                   # HTML templates for web app
├── 📁 uploads/                     # Uploaded images (web app)
└── 📁 __pycache__/                # Python cache files
```

---

## 🔧 Troubleshooting

### Common Issues and Solutions

#### 1. **CUDA Out of Memory Error**
```bash
# Reduce batch size
python train.py --batch-size 8  # or smaller

# Use gradient accumulation
python train.py --batch-size 4 --accumulate 4
```

#### 2. **Module Not Found Error**
```bash
# Ensure all dependencies are installed
pip install -r requirements.txt

# Check Python path
export PYTHONPATH="${PYTHONPATH}:$(pwd)"
```

#### 3. **Dataset Path Issues**
- Verify paths in `data.yaml` are correct
- Use absolute paths if relative paths fail
- Ensure dataset structure matches expected format

#### 4. **Web App Not Loading**
```bash
# Check if Flask is installed
pip install Flask

# Verify port availability
netstat -an | findstr :5000  # Windows
lsof -i :5000               # macOS/Linux
```

#### 5. **GPS Extraction Fails**
```bash
# Install required GPS library
pip install piexif

# Test with sample images
python test_gps_extraction.py
```

### Performance Optimization

1. **Use GPU for Training**
   ```bash
   python train.py --device 0  # Use first GPU
   ```

2. **Cache Dataset for Faster Loading**
   ```bash
   python train.py --cache disk  # Cache to disk
   python train.py --cache ram   # Cache to RAM (if sufficient memory)
   ```

3. **Mixed Precision Training**
   ```bash
   python train.py --amp  # Automatic Mixed Precision
   ```

---

## 🤝 Contributing

We welcome contributions! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📞 Support

For questions and support:

- 📧 **Email**: [your-email@domain.com]
- 🐛 **Issues**: [GitHub Issues](https://github.com/Rehman1995/AgriWeedDetection/issues)
- 📖 **Documentation**: This README file

---

## 📊 Results and Performance

Our modified YOLOv5 architecture achieves:

- **mAP@0.5**: 85.2% on test dataset
- **Precision**: 82.7%
- **Recall**: 87.9%
- **F1-Score**: 85.2%

### Comparison with Baseline Models

| Model | mAP@0.5 | Precision | Recall | F1-Score |
|-------|---------|-----------|---------|----------|
| YOLOv5s (baseline) | 78.4% | 76.2% | 80.1% | 78.1% |
| **YOLOv5s (modified)** | **85.2%** | **82.7%** | **87.9%** | **85.2%** |
| YOLOv10 | 79.8% | 77.5% | 82.3% | 79.8% |
| RT-DETR | 81.2% | 78.9% | 83.7% | 81.2% |

---

## 📁 Dataset

You can download the dataset used in this study from the following link:  
📥 [Google Drive – Dataset](https://drive.google.com/drive/folders/1s4LmaWyT2hOpbk4pm-X65qN5lNkH3K0a?usp=sharing)

---

## 🧠 Framework Overview

![Framework Overview](https://github.com/Rehman1995/Yolov5_weed_detection/assets/46449452/0395ecd5-4fa3-4a85-a5c1-3f4765795bdb)

---

## 🔍 Model Architecture

![Model Architecture](https://github.com/Rehman1995/Yolov5_weed_detection/assets/46449452/41ef3e94-5cc2-4d39-8b1c-e9a2bb1abf8d)

---

## 🧪 Output Predictions

### Sample 1
![Prediction Sample 1](https://github.com/Rehman1995/Yolov5_weed_detection/assets/46449452/05509da6-e0ab-4378-bf23-f490ffbea594)

### Sample 2
![Prediction Sample 2](https://github.com/Rehman1995/Yolov5_weed_detection/assets/46449452/2bd30262-732c-4b7a-abe4-42d32bdf4f4e)

---

## 📖 Citation

If you use this work, please cite our paper:

```bibtex
@article{rehman2024advanced,
  title={Advanced drone-based weed detection using feature-enriched deep learning approach},
  author={Rehman, Mobeen Ur and Eesaar, Hassan and Abbas, Zeeshan and Seneviratne, Lakmal and Hussain, Irfan and Chong, Kil To},
  journal={Knowledge-Based Systems},
  volume={305},
  pages={112655},
  year={2024},
  publisher={Elsevier}
}
```

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- Thanks to all contributors who helped with this research
- Special thanks to the agricultural research community
- Dataset contributors and the drone imagery providers

---

**Happy Weed Detecting! 🌱🚁**
