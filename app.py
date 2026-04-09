from flask import Flask, request, send_file, render_template
from PIL import Image
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from pdf2image import convert_from_path
import os, uuid

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "output"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

LABEL_WIDTH_IN = 5.5
LABEL_HEIGHT_IN = 4.25
PAGE_WIDTH, PAGE_HEIGHT = letter
DPI = 300


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


def extract_images(file) -> list[str]:
    """Save uploaded file and return a list of image paths (one per label)."""
    ext = os.path.splitext(file.filename)[1].lower()
    saved_path = os.path.join(UPLOAD_FOLDER, f"{uuid.uuid4()}{ext}")
    file.save(saved_path)

    if ext == ".pdf":
        # Rasterize every page of the PDF at DPI resolution
        pages = convert_from_path(saved_path, dpi=DPI)
        paths = []
        for page in pages:
            img_path = os.path.join(UPLOAD_FOLDER, f"{uuid.uuid4()}.png")
            page.save(img_path, "PNG")
            paths.append(img_path)
        return paths
    else:
        # Plain image — rename to .png so the rest of the pipeline is consistent
        img_path = saved_path if ext == ".png" else saved_path.replace(ext, ".png")
        if ext != ".png":
            Image.open(saved_path).save(img_path, "PNG")
        return [img_path]


@app.route("/generate", methods=["POST"])
def generate():
    files = request.files.getlist("labels")
    if not files:
        return "No files uploaded", 400

    # Collect all label image paths (PDFs expand to multiple pages)
    all_images = []
    for file in files:
        all_images.extend(extract_images(file))

    if not all_images:
        return "No valid labels found", 400

    pdf_path = os.path.join(OUTPUT_FOLDER, f"{uuid.uuid4()}.pdf")
    c = canvas.Canvas(pdf_path, pagesize=letter)

    slot = 0  # 0 = top, 1 = bottom

    for img_path in all_images:
        place_label(c, img_path, slot)

        if slot == 1:
            c.showPage()
            slot = 0
        else:
            slot = 1

    if slot == 1:
        c.showPage()

    c.save()
    return send_file(pdf_path, as_attachment=True)


def place_label(c, image_path, slot):
    img = Image.open(image_path)

    w, h = img.size
    if h > w:
        img = img.rotate(90, expand=True)
        w, h = img.size

    max_w_px = int(LABEL_WIDTH_IN * DPI)
    max_h_px = int(LABEL_HEIGHT_IN * DPI)
    scale = min(max_w_px / w, max_h_px / h)

    new_size = (int(w * scale), int(h * scale))
    img = img.resize(new_size, Image.LANCZOS)

    temp_img = image_path.replace(".png", "_fit.png")
    img.save(temp_img)

    label_w_pts = LABEL_WIDTH_IN * 72
    label_h_pts = LABEL_HEIGHT_IN * 72
    img_w_pts = new_size[0] * 72 / DPI
    img_h_pts = new_size[1] * 72 / DPI

    label_x = (PAGE_WIDTH - label_w_pts) / 2

    if slot == 0:
        label_y = PAGE_HEIGHT - label_h_pts - 36
    else:
        label_y = 36

    img_x = label_x + (label_w_pts - img_w_pts) / 2
    img_y = label_y + (label_h_pts - img_h_pts) / 2

    c.drawImage(temp_img, img_x, img_y, img_w_pts, img_h_pts)


if __name__ == "__main__":
    app.run(debug=True)