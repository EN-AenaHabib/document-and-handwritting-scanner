<div align="center">

<img src="https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white"/>
<img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
<img src="https://img.shields.io/badge/Gradio-FF7C00?style=for-the-badge&logo=gradio&logoColor=white"/>
<img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white"/>

<br/><br/>

# 📄 Clean Smart Document Scanner

### *Auto-detects, flattens, and cleans any document photo into a crisp scan*

<br/>

> Upload a photo of a receipt, notes page, ID card, or any document —  
> get back a clean **black text on white background** scan, ready to save or share.

<br/>

[![Python](https://img.shields.io/badge/Python-3.8+-blue?style=flat-square)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=flat-square)]()
[![Interface](https://img.shields.io/badge/Interface-Gradio-orange?style=flat-square)](https://gradio.app)

</div>

---

## 🖼️ Output Preview

<div align="center">

| Input (Raw Photo) | Output (Clean Scan) |
|:-:|:-:|
| Tilted, noisy, shadowed | Flat, sharp, black & white |
| ![input](https://placehold.co/300x200/e8e8e8/555555?text=Raw+Photo) | ![output](https://placehold.co/300x200/ffffff/000000?text=Clean+Scan) |

> *Replace the placeholder images above with actual screenshots after running the app*

</div>

---

## ✨ Features

| Feature | Description |
|---|---|
| 🔍 **Edge Detection** | Automatically finds document borders using Canny |
| 📐 **Perspective Correction** | Flattens tilted or angled pages |
| 🧹 **Noise Removal** | Median + Bilateral filters clean camera noise |
| ⬛ **Adaptive Threshold** | Produces crisp black text on pure white background |
| 🔬 **Morphological Cleaning** | Removes leftover pepper noise from binary image |
| ✏️ **Contrast Enhancement** | Sharpens text for maximum readability |
| 🌐 **Gradio Interface** | Clean drag-and-drop web UI — no code needed to use |

---

## ⚙️ Pipeline

Every image goes through this exact sequence:

```
📷  Upload Photo
        │
        ▼
🔘  Grayscale Conversion
        │
        ▼
🌫️  Median Filter  ──────────────────── removes salt-and-pepper noise
        │
        ▼
🎯  Bilateral Filter ────────────────── smooths texture, keeps edges
        │
        ▼
📏  Canny Edge Detection ────────────── finds document outline
        │
        ▼
🔷  Document Contour Detection ──────── locates the 4 corners
        │
        ▼
📐  Perspective Transform ───────────── flattens / de-skews the page
        │
        ▼
⬛  Adaptive Threshold ──────────────── black text / white background
        │
        ▼
🔬  Morphological Closing ───────────── fills gaps in thin characters
        │
        ▼
✏️  Laplacian Sharpening ────────────── enhances text clarity
        │
        ▼
✅  Clean Scanned Document
```

---

## 🚀 Quick Start

### 1. Clone the repo

```bash
git clone https://github.com/yourusername/smart-document-scanner.git
cd smart-document-scanner
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the app

```bash
python app.py
```

### 4. Open in browser

```
http://localhost:7860
```

Upload any document photo → click **Scan** → download the result.

---

## 📦 Tech Stack

```
Python 3.8+
├── opencv-python      — all image processing operations
├── numpy              — array math
└── gradio             — web interface
```

---

## 🗂️ Project Structure

```
smart-document-scanner/
│
├── app.py                  ← main Gradio app (run this)
├── scanner.py              ← core image processing pipeline
├── requirements.txt        ← dependencies
├── README.md               ← this file
│
└── examples/
    ├── sample_input.jpg    ← example raw photo
    └── sample_output.jpg   ← example clean scan
```

---

## 🔬 Techniques Used

<details>
<summary><b>Click to expand — full explanation of each step</b></summary>

<br/>

**Median Filter**  
Replaces each pixel with the median of its neighbors. Non-linear — specifically designed to kill salt-and-pepper noise without blurring edges.

**Bilateral Filter**  
Like Gaussian blur but edge-aware. It only averages pixels that are similar in brightness, so document borders stay sharp while background texture gets smoothed.

**Canny Edge Detection**  
Two-stage edge finder: first computes gradient intensity, then applies dual thresholding to keep only strong, well-connected edges. Ideal for finding document outlines.

**Perspective Transform**  
Once the 4 corner points of the document are found, this maps them to a perfect rectangle — effectively "unfolding" a tilted or angled photo.

**Adaptive Thresholding**  
Instead of one global threshold, it computes a local threshold per region. Handles uneven lighting and shadows that a fixed threshold would fail on.

**Morphological Closing (dilate → erode)**  
Fills small black gaps inside characters caused by thresholding. Keeps text solid and readable.

**Laplacian Sharpening**  
Detects rapid pixel changes and amplifies them. Final step to make text as crisp as possible.

</details>

---

## 🔭 Future Improvements

- [ ] **Multi-scan modes** — Black & White / Color / High Contrast
- [ ] **Auto text orientation** — detect and correct upside-down or rotated text
- [ ] **PDF export** — batch scan multiple pages into a single PDF
- [ ] **Mobile distortion correction** — handle fisheye from phone cameras
- [ ] **OCR integration** — extract text from the scanned document (Tesseract)
- [ ] **Batch processing** — scan an entire folder of images at once
- [ ] **Shadow removal** — dedicated preprocessing for heavily shadowed photos
- [ ] **Auto crop** — detect and remove black borders after perspective correction

---

## 📋 Requirements

```txt
opencv-python>=4.5.0
numpy>=1.20.0
gradio>=3.0.0
```

---

## 🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first.

1. Fork the repo
2. Create your branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m 'Add your feature'`
4. Push: `git push origin feature/your-feature`
5. Open a Pull Request

---

<div align="center">

Made with OpenCV + Python

⭐ Star this repo if it helped you!

</div>
