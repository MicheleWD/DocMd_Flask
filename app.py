"""Application web Flask : conversion de documents en Markdown.

Gère l'extraction des images et l'OCR des PDF scannés. Chaque conversion est
stockée dans ``outputs/<id>/`` (fichier .md + dossier images/) afin de pouvoir
afficher les images dans l'aperçu et proposer un téléchargement ZIP.
"""

import io
import os
import shutil
import uuid
import zipfile

from flask import (
    Flask,
    abort,
    flash,
    redirect,
    render_template,
    request,
    send_file,
    send_from_directory,
    url_for,
)
from werkzeug.utils import secure_filename

from converters import CONVERTERS, convert, output_ext

app = Flask(__name__)
app.secret_key = "change-me-en-prod"
app.config["MAX_CONTENT_LENGTH"] = 64 * 1024 * 1024  # 64 Mo max

BASE_DIR = os.path.dirname(__file__)
UPLOAD_DIR = os.path.join(BASE_DIR, "uploads")
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")
os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

ALLOWED = set(CONVERTERS.keys())


def _allowed(filename):
    return os.path.splitext(filename)[1].lower() in ALLOWED


def _safe_job_dir(job_id):
    """Renvoie le dossier d'une conversion en validant l'identifiant."""
    # job_id doit être un uuid hex : empêche toute traversée de chemin.
    if not job_id or any(c not in "0123456789abcdef" for c in job_id):
        abort(404)
    path = os.path.join(OUTPUT_DIR, job_id)
    if not os.path.isdir(path):
        abort(404)
    return path


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html", formats=sorted(ALLOWED))


@app.route("/convert", methods=["POST"])
def convert_route():
    file = request.files.get("file")
    if file is None or file.filename == "":
        flash("Aucun fichier sélectionné.")
        return redirect(url_for("index"))

    if not _allowed(file.filename):
        flash(f"Format non supporté. Formats acceptés : {', '.join(sorted(ALLOWED))}")
        return redirect(url_for("index"))

    filename = secure_filename(file.filename)
    saved_path = os.path.join(UPLOAD_DIR, filename)
    file.save(saved_path)

    try:
        markdown, images = convert(saved_path)
    except Exception as exc:  # noqa: BLE001
        flash(f"Erreur lors de la conversion : {exc}")
        return redirect(url_for("index"))
    finally:
        if os.path.exists(saved_path):
            os.remove(saved_path)

    out_name = os.path.splitext(filename)[0] + output_ext(saved_path)

    # Stocke le résultat (md + images) dans un dossier de travail dédié.
    job_id = uuid.uuid4().hex
    job_dir = os.path.join(OUTPUT_DIR, job_id)
    os.makedirs(job_dir, exist_ok=True)

    with open(os.path.join(job_dir, out_name), "w", encoding="utf-8") as fh:
        fh.write(markdown)

    if images:
        img_dir = os.path.join(job_dir, "images")
        os.makedirs(img_dir, exist_ok=True)
        for name, blob in images:
            with open(os.path.join(img_dir, name), "wb") as fh:
                fh.write(blob)

    # Mémorise le nom du fichier de sortie pour les routes de téléchargement.
    with open(os.path.join(job_dir, ".mdname"), "w", encoding="utf-8") as fh:
        fh.write(out_name)

    if request.form.get("action") == "download":
        return redirect(url_for("download", job_id=job_id))

    return render_template(
        "result.html",
        markdown=markdown,
        md_name=out_name,
        source=filename,
        job_id=job_id,
        image_names=[name for name, _ in images],
        formats=sorted(ALLOWED),
    )


@app.route("/file/<job_id>/images/<path:name>")
def job_image(job_id, name):
    """Sert une image extraite (pour l'aperçu)."""
    job_dir = _safe_job_dir(job_id)
    return send_from_directory(os.path.join(job_dir, "images"), name)


@app.route("/download/<job_id>")
def download(job_id):
    """Télécharge le .md seul, ou un .zip (md + images) s'il y a des images."""
    job_dir = _safe_job_dir(job_id)
    with open(os.path.join(job_dir, ".mdname"), encoding="utf-8") as fh:
        md_name = fh.read().strip()

    img_dir = os.path.join(job_dir, "images")
    has_images = os.path.isdir(img_dir) and os.listdir(img_dir)

    if not has_images:
        mimetype = "text/plain" if md_name.lower().endswith(".txt") else "text/markdown"
        return send_file(
            os.path.join(job_dir, md_name),
            mimetype=mimetype,
            as_attachment=True,
            download_name=md_name,
        )

    # Construit un ZIP en mémoire : le .md + le dossier images/.
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.write(os.path.join(job_dir, md_name), md_name)
        for name in os.listdir(img_dir):
            zf.write(os.path.join(img_dir, name), f"images/{name}")
    buffer.seek(0)

    zip_name = os.path.splitext(md_name)[0] + ".zip"
    return send_file(
        buffer,
        mimetype="application/zip",
        as_attachment=True,
        download_name=zip_name,
    )


if __name__ == "__main__":
    app.run(debug=True, port=5000)
