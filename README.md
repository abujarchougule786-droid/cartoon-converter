# 🎨 Cartoon Image Generator using Python & OpenCV

Convert any image into a cartoon-style image using Python and OpenCV.

## ✨ Features

- Converts photos into cartoon-style images
- Edge detection using Adaptive Threshold
- Smooth color effect using Bilateral Filter
- Saves the cartoon image automatically
- Easy to understand and beginner-friendly

## 🛠️ Technologies Used

- Python 3.x
- OpenCV
- NumPy

## 📁 Project Structure

```
cartoon-image-generator/
│── cartoon.py
│── photo.jpg
│── cartoon_output.jpg
│── requirements.txt
│── README.md
```

## 📦 Installation

Clone the repository:

```bash
git clone https://github.com/abujarchougule786-droid/cartoon-image-generator.git
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## ▶️ Run the Project

```bash
python cartoon.py
```

## 📸 Input

Place your image in the project folder and name it:

```
photo.jpg
```

## 📤 Output

The program generates:

```
cartoon_output.jpg
```

## 🧠 How It Works

1. Reads the input image.
2. Converts it to grayscale.
3. Applies median blur to reduce noise.
4. Detects edges using Adaptive Threshold.
5. Applies Bilateral Filter for smooth colors.
6. Combines edges and colors to create a cartoon effect.
7. Saves the final cartoon image.

## 📷 Example

**Input:** `photo.jpg`

**Output:** `cartoon_output.jpg`

## 👨‍💻 Author

**Abujar Chougule**

GitHub: https://github.com/abujarchougule786-droid

## ⭐ Repository

https://github.com/abujarchougule786-droid/cartoon-image-generator