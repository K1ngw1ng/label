from flask import Flask, request, send_file, render_template, jsonify
from PIL import Image
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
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

@app.route("/generate", methods=["POST"])
def generate():
    files = request.files.getlist("labels")
    if not files:
        return "No files uploaded", 400

    pdf_path = os.path.join(OUTPUT_FOLDER, f"{uuid.uuid4()}.pdf")
    c = canvas.Canvas(pdf_path, pagesize=letter)

    slot = 0  # 0 = top, 1 = bottom

    for file in files:
        img_path = os.path.join(UPLOAD_FOLDER, f"{uuid.uuid4()}.png")
        file.save(img_path)

        place_label(c, img_path, slot)

        if slot == 1:
            c.showPage()
            slot = 0
        else:
            slot = 1

    # If last page only had top filled, still finalize page
    if slot == 1:
        c.showPage()

    c.save()
    return send_file(pdf_path, as_attachment=True)

def place_label(c, image_path, slot):
    img = Image.open(image_path)

    # Rotate if taller than wide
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
        # Top label
        label_y = PAGE_HEIGHT - label_h_pts - 36
    else:
        # Bottom label
        label_y = 36

    img_x = label_x + (label_w_pts - img_w_pts) / 2
    img_y = label_y + (label_h_pts - img_h_pts) / 2

    c.drawImage(temp_img, img_x, img_y, img_w_pts, img_h_pts)

if __name__ == "__main__":
    app.run(debug=True)