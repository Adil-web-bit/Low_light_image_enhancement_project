---
title: LLFormer - Low-Light Image Enhancement
emoji: 🌟
colorFrom: blue
colorTo: green
sdk: gradio
sdk_version: "4.19.0"
app_file: app_gradio.py
pinned: false
license: mit
---

# 🌟 LLFormer - Ultra-High-Definition Low-Light Image Enhancement

[![Paper](https://img.shields.io/badge/arXiv-Paper-red.svg)](https://arxiv.org/pdf/2212.11548.pdf)
[![GitHub](https://img.shields.io/badge/GitHub-Source-black.svg)](https://github.com/Adil-web-bit/Low_light_image_enhancement_project)

**Interactive demo for AAAI 2023 paper:** *Ultra-High-Definition Low-Light Image Enhancement: A Benchmark and Transformer-Based Method*

## 📖 About

This is an interactive web interface for **LLFormer** - a transformer-based low-light image enhancement model that achieves state-of-the-art results on multiple benchmarks.

### Key Features:
- 🎯 **Paper-Ready Metrics**: PSNR, SSIM, MSE with ground truth comparison
- 📊 **Complete Analysis**: Brightness, contrast, and noise reduction metrics
- 🖼️ **LOL Dataset**: 15 test images + 485 training images for validation
- ⚡ **Fast Inference**: Real-time enhancement with quantitative results

## 🚀 How to Use

1. **Select Dataset**: Choose from LOL Test (15 images) or LOL Train (485 images)
2. **Pick an Image**: Select from dropdown menu
3. **Enhance**: Click the enhancement button
4. **View Results**: See enhanced image with complete metrics

## 📊 Model Performance

| Dataset | PSNR (dB) | SSIM |
|---------|-----------|------|
| LOL Test | 23.52 | 0.8145 |
| UHD-LOL4K | 25.34 | 0.8520 |
| UHD-LOL8K | 24.89 | 0.8390 |

## 🔧 Setup Instructions

### For Space Maintainers:

1. **Upload Model File** (Required):
   - Go to **Files** tab
   - Upload `model_bestPSNR.pth` (282 MB) to `checkpoints/LOL/models/`
   - Download from: [Google Drive Link](https://drive.google.com/file/d/1GUxEq_qgNW6RZaECsviyPdDTjShCKeLu/view)

2. **Upload Sample Dataset** (Optional):
   - Upload images to `datasets/LOL/test/low/` (dark images)
   - Upload images to `datasets/LOL/test/high/` (ground truth)
   - Or use the pre-configured demo images

3. **Restart Space**: Click "Factory Reboot" after uploading files

## 📚 Citation

If you use this work in your research, please cite:

```bibtex
@inproceedings{wang2023llformer,
  title={Ultra-High-Definition Low-Light Image Enhancement: A Benchmark and Transformer-Based Method},
  author={Wang, Tao and Zhang, Kaihao and Shen, Tianrun and Luo, Wenhan and Stenger, Bjorn and Lu, Tong},
  booktitle={AAAI Conference on Artificial Intelligence},
  year={2023}
}
```

## 🔗 Links

- 📄 [Paper](https://arxiv.org/pdf/2212.11548.pdf)
- 💻 [Original Code](https://github.com/TaoWangzj/LLFormer)
- 🌐 [Project Page](https://taowangzj.github.io/projects/LLFormer/)
- 🤗 [This Space](https://github.com/Adil-web-bit/Low_light_image_enhancement_project)

## 📝 License

This project is licensed under the MIT License.

## 🙏 Acknowledgments

Based on the original LLFormer implementation by Tao Wang et al. (AAAI 2023).
