import cv2
import numpy as np
import gradio as gr

def order_points(pts):
    rect = np.zeros((4,2),dtype="float32")
    s = pts.sum(axis=1)
    rect[0] = pts[np.argmin(s)]
    rect[2] = pts[np.argmax(s)]
    diff = np.diff(pts,axis=1)
    rect[1] = pts[np.argmin(diff)]
    rect[3] = pts[np.argmax(diff)]
    return rect

def four_point_transform(image, pts):
    rect = order_points(pts)
    (tl,tr,br,bl) = rect
    widthA = np.linalg.norm(br-bl)
    widthB = np.linalg.norm(tr-tl)
    maxWidth = int(max(widthA,widthB))
    heightA = np.linalg.norm(tr-br)
    heightB = np.linalg.norm(tl-bl)
    maxHeight = int(max(heightA,heightB))
    dst = np.array([
        [0,0],
        [maxWidth-1,0],
        [maxWidth-1,maxHeight-1],
        [0,maxHeight-1]
    ],dtype="float32")
    M = cv2.getPerspectiveTransform(rect,dst)
    warped = cv2.warpPerspective(image,M,(maxWidth,maxHeight))
    return warped

def scan_document(image):
    img = np.array(image)

    # 1️⃣ Slight denoise & preserve edges
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    denoise = cv2.medianBlur(gray,3)
    denoise = cv2.bilateralFilter(denoise,9,75,75)

    # 2️⃣ Edge detection for document corners
    edges = cv2.Canny(denoise,50,150)
    contours,_ = cv2.findContours(edges, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
    contours = sorted(contours, key=cv2.contourArea, reverse=True)[:5]

    doc = None
    for c in contours:
        peri = cv2.arcLength(c,True)
        approx = cv2.approxPolyDP(c,0.02*peri,True)
        if len(approx)==4:
            doc = approx
            break

    # 3️⃣ Perspective correction
    if doc is not None:
        warped = four_point_transform(img, doc.reshape(4,2))
    else:
        warped = img

    gray_warp = cv2.cvtColor(warped, cv2.COLOR_BGR2GRAY)

    # 4️⃣ Adaptive threshold for black text on white background
    scanned = cv2.adaptiveThreshold(
        gray_warp,
        255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        15,
        10
    )

    # 5️⃣ Morphological cleaning (remove pepper noise dots)
    kernel = np.ones((2,2), np.uint8)
    clean = cv2.morphologyEx(scanned, cv2.MORPH_OPEN, kernel)
    clean = cv2.morphologyEx(clean, cv2.MORPH_CLOSE, kernel)

    # 6️⃣ Optional contrast enhancement (makes text sharper)
    clean = cv2.bitwise_not(clean)
    clean = cv2.equalizeHist(clean)
    clean = cv2.bitwise_not(clean)

    return clean

# Gradio interface
interface = gr.Interface(
    fn=scan_document,
    inputs=gr.Image(type="numpy", label="Upload Document"),
    outputs=gr.Image(type="numpy", label="Scanned Output"),
    title="📄 Clean Smart Document Scanner",
    description="Upload a document image and get a clean scanned version (white background, black text) with minimal noise."
)

interface.launch()
