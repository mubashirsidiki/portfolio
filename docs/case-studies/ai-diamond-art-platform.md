[← Back to Projects](../projects/index.md)

# AI Diamond Art Design Platform

Turning a photo into a diamond art pattern by hand takes a lot of tedious color matching. This backend API automates it: upload an image, pick a bead size and color count, and get back a printable SVG pattern mapped to real DMC thread and bead colors.

---

## What It Does

- **Edge Detection:** Runs Canny edge detection via OpenCV to sharpen outlines so patterns are easier to follow.
- **Color Quantization & DMC Mapping:** Shrinks the image palette with KMeans clustering, then maps each color to the closest real-world DMC bead/thread color using Euclidean distance in RGB space.
- **SVG Pattern Generation:** Builds scalable, printable SVG files with color-coded rectangles, with optional bead or shape image overlays for a more realistic preview.
- **Cloud Storage:** Saves generated outputs locally or uploads them to AWS S3 and returns a presigned download URL.

Built for DIY crafters, small businesses selling custom kits, and artists turning their work into bead patterns.

---

## How It Works

Each request is stateless. The client uploads an image along with options like bead size, target color count, and output style (rectangles, beads, or shapes). FastAPI runs the pipeline server-side:

1. Applies OpenCV Canny edge detection if requested.
2. Quantizes the palette with scikit-learn's `KMeans`.
3. Maps each cluster color to the nearest DMC color using NumPy RGB distance calculations.
4. Generates the labeled SVG using Pillow and XML, optionally overlaying bead or shape images.
5. Writes temporary files locally, uploads to AWS S3 via background jobs, and returns the download link.

The main tradeoff was tuning palette reduction against DMC color accuracy, since arbitrary photos have to fit inside a fixed physical bead catalog. Using NumPy kept processing fast on larger uploads.

---

## Architecture

```text
User
  ↓
[Frontend Uploads Image & Options]
  ↓
Backend
  ↓
[API Endpoint Receives Request]
  ↓
[Image Processing Pipeline]
    → Edge Detection
    → Color Quantization
    → Color Mapping to DMC
    → SVG Generation
    → (Optional) Overlay Bead/Shape Images
  ↓
[Temporary File Storage]
  ↓
[Save to Cloud or Local Storage]
  ↓
[Return Download Link or S3 URL]
  ↓
User Downloads SVG Pattern
```

---

## Tech Stack

- **Backend:** Python 3.11+, FastAPI, Uvicorn, Poetry, Pydantic, custom logging
- **Image Processing & ML:** OpenCV, scikit-learn (KMeans), Pillow (PIL), NumPy
- **Storage:** AWS S3 (via `boto3` with presigned URLs)
