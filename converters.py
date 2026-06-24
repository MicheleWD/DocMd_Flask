"""Convertisseurs de documents (.pptx, .pdf, .docx) vers Markdown.

Chaque convertisseur renvoie un tuple ``(markdown, images)`` où ``images`` est
une liste de tuples ``(nom_fichier, octets)`` à écrire dans un sous-dossier
``images/`` à côté du Markdown.

Fonctionnalités :
- Extraction des images intégrées (docx, pptx, pdf), référencées dans le .md.
- OCR (RapidOCR) en repli pour les pages PDF sans texte (PDF scannés).
"""

import os

import fitz  # PyMuPDF
import pdfplumber
from docx import Document
from docx.table import Table
from docx.text.paragraph import Paragraph
from pptx import Presentation

# Moteur OCR chargé paresseusement (le premier appel initialise les modèles).
_ocr_engine = None


def _ocr_image(png_bytes):
    """Lance l'OCR sur une image PNG et renvoie le texte détecté."""
    global _ocr_engine
    if _ocr_engine is None:
        from rapidocr_onnxruntime import RapidOCR

        _ocr_engine = RapidOCR()

    import numpy as np
    from PIL import Image
    import io

    img = Image.open(io.BytesIO(png_bytes)).convert("RGB")
    result, _ = _ocr_engine(np.array(img))
    if not result:
        return ""
    # result : liste de [box, texte, score]
    return "\n".join(line[1] for line in result)


# --------------------------------------------------------------------------- #
# DOCX
# --------------------------------------------------------------------------- #
def docx_to_markdown(path):
    doc = Document(path)
    lines = []
    images = []

    # Pré-collecte des images du document (rId -> nom de fichier exporté).
    rel_to_name = {}
    for rel_id, rel in doc.part.rels.items():
        if "image" in rel.reltype:
            blob = rel.target_part.blob
            ext = os.path.splitext(rel.target_part.partname)[1] or ".png"
            name = f"image{len(images) + 1}{ext}"
            images.append((name, blob))
            rel_to_name[rel_id] = name

    body = doc.element.body
    for child in body.iterchildren():
        if child.tag.endswith("}p"):
            para = Paragraph(child, doc)
            lines.append(_paragraph_to_md(para))
            # Images inline éventuelles dans ce paragraphe.
            for embed in _para_image_rids(child):
                if embed in rel_to_name:
                    lines.append(f"![{rel_to_name[embed]}](images/{rel_to_name[embed]})")
        elif child.tag.endswith("}tbl"):
            table = Table(child, doc)
            lines.extend(_table_to_md(table))
            lines.append("")

    return _clean("\n".join(lines)), images


def _para_image_rids(p_element):
    """Extrait les identifiants de relation (r:embed) des images d'un paragraphe."""
    rids = []
    for blip in p_element.iter("{http://schemas.openxmlformats.org/drawingml/2006/main}blip"):
        embed = blip.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed")
        if embed:
            rids.append(embed)
    return rids


def _paragraph_to_md(para):
    text = para.text.strip()
    if not text:
        return ""

    style = (para.style.name or "").lower()

    if style.startswith("heading"):
        digits = "".join(c for c in style if c.isdigit())
        level = int(digits) if digits else 1
        level = min(max(level, 1), 6)
        return f"{'#' * level} {text}"

    if style.startswith("title"):
        return f"# {text}"

    if "list bullet" in style or "list paragraph" in style:
        return f"- {text}"

    if "list number" in style:
        return f"1. {text}"

    return text


def _table_to_md(table):
    rows = []
    for row in table.rows:
        cells = [cell.text.strip().replace("\n", " ") for cell in row.cells]
        rows.append("| " + " | ".join(cells) + " |")

    if not rows:
        return []

    col_count = rows[0].count("|") - 1
    separator = "| " + " | ".join(["---"] * col_count) + " |"
    return [rows[0], separator] + rows[1:]


# --------------------------------------------------------------------------- #
# PPTX
# --------------------------------------------------------------------------- #
def pptx_to_markdown(path):
    prs = Presentation(path)
    lines = []
    images = []

    for index, slide in enumerate(prs.slides, start=1):
        lines.append(f"## Diapositive {index}")
        lines.append("")

        title_shape = slide.shapes.title
        title_id = title_shape.shape_id if title_shape is not None else None

        for shape in slide.shapes:
            # Image.
            if shape.shape_type == 13 or getattr(shape, "image", None) is not None:
                try:
                    image = shape.image
                    ext = "." + (image.ext or "png")
                    name = f"slide{index}_image{len(images) + 1}{ext}"
                    images.append((name, image.blob))
                    lines.append(f"![{name}](images/{name})")
                    lines.append("")
                    continue
                except (AttributeError, ValueError):
                    pass

            if shape.has_table:
                lines.extend(_pptx_table_to_md(shape.table))
                lines.append("")
                continue

            if not shape.has_text_frame:
                continue

            if title_id is not None and shape.shape_id == title_id:
                title = shape.text_frame.text.strip()
                if title:
                    lines.append(f"### {title}")
                    lines.append("")
                continue

            for para in shape.text_frame.paragraphs:
                text = "".join(run.text for run in para.runs).strip()
                if not text:
                    continue
                if para.level and para.level > 0:
                    lines.append(f"{'  ' * (para.level - 1)}- {text}")
                else:
                    lines.append(f"- {text}")

        lines.append("")

    return _clean("\n".join(lines)), images


def _pptx_table_to_md(table):
    rows = []
    for row in table.rows:
        cells = [cell.text.strip().replace("\n", " ") for cell in row.cells]
        rows.append("| " + " | ".join(cells) + " |")

    if not rows:
        return []

    col_count = rows[0].count("|") - 1
    separator = "| " + " | ".join(["---"] * col_count) + " |"
    return [rows[0], separator] + rows[1:]


# --------------------------------------------------------------------------- #
# PDF
# --------------------------------------------------------------------------- #
def pdf_to_markdown(path):
    lines = []
    images = []

    # Ouverture en parallèle : pdfplumber pour texte/tableaux, fitz pour images/OCR.
    doc = fitz.open(path)

    with pdfplumber.open(path) as pdf:
        for index, page in enumerate(pdf.pages, start=1):
            lines.append(f"## Page {index}")
            lines.append("")

            text = (page.extract_text() or "").strip()

            if not text:
                # Page sans couche texte -> OCR sur le rendu de la page.
                ocr_text = _ocr_pdf_page(doc, index - 1)
                if ocr_text.strip():
                    lines.append("<!-- texte extrait par OCR -->")
                    for raw in ocr_text.split("\n"):
                        if raw.strip():
                            lines.append(raw.strip())
                    lines.append("")
            else:
                for raw in text.split("\n"):
                    if raw.strip():
                        lines.append(raw.strip())
                lines.append("")

            for table in page.extract_tables():
                lines.extend(_pdf_table_to_md(table))
                lines.append("")

            # Images intégrées de la page.
            for img_name, img_bytes in _pdf_page_images(doc, index - 1, len(images)):
                images.append((img_name, img_bytes))
                lines.append(f"![{img_name}](images/{img_name})")
                lines.append("")

    doc.close()
    return _clean("\n".join(lines)), images


def _ocr_pdf_page(doc, page_index):
    """Rend une page PDF en PNG haute résolution puis applique l'OCR."""
    page = doc[page_index]
    # Zoom x2 pour améliorer la précision de l'OCR.
    pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))
    return _ocr_image(pix.tobytes("png"))


def _pdf_page_images(doc, page_index, start_count):
    """Extrait les images bitmap intégrées d'une page PDF."""
    out = []
    page = doc[page_index]
    for img in page.get_images(full=True):
        xref = img[0]
        try:
            base = doc.extract_image(xref)
        except Exception:  # noqa: BLE001
            continue
        ext = "." + base.get("ext", "png")
        name = f"page{page_index + 1}_image{start_count + len(out) + 1}{ext}"
        out.append((name, base["image"]))
    return out


def _pdf_table_to_md(table):
    rows = []
    for row in table:
        cells = [(c or "").strip().replace("\n", " ") for c in row]
        rows.append("| " + " | ".join(cells) + " |")

    if not rows:
        return []

    col_count = rows[0].count("|") - 1
    separator = "| " + " | ".join(["---"] * col_count) + " |"
    return [rows[0], separator] + rows[1:]


# --------------------------------------------------------------------------- #
def _clean(text):
    out = []
    blank = False
    for line in text.split("\n"):
        if line.strip() == "":
            if not blank:
                out.append("")
            blank = True
        else:
            out.append(line.rstrip())
            blank = False
    return "\n".join(out).strip() + "\n"


CONVERTERS = {
    ".docx": docx_to_markdown,
    ".pptx": pptx_to_markdown,
    ".pdf": pdf_to_markdown,
}


def convert(path):
    """Convertit un fichier vers Markdown selon son extension.

    Renvoie ``(markdown, images)``.
    """
    ext = os.path.splitext(path)[1].lower()
    if ext not in CONVERTERS:
        raise ValueError(f"Format non supporté : {ext}")
    return CONVERTERS[ext](path)
