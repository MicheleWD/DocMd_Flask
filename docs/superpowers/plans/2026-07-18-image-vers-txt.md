# Conversion image → texte brut (.txt) — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Ajouter la conversion d'images `.jpg`/`.jpeg`/`.png` en texte brut `.txt` (fidélité spatiale + mot à mot) à l'app web Flask et bureau Tkinter, en réutilisant RapidOCR.

**Architecture:** Une fonction pure `_reconstruct_layout(ocr_result)` reconstruit la disposition du texte à partir des boîtes renvoyées par l'OCR (testable sans moteur OCR). `image_to_text(path)` enchaîne : lecture image → OCR (modèle latin FR si présent, repli sinon) → reconstruction. Un helper `output_ext(path)` route la sortie `.txt` (images) vs `.md` (documents). `app.py` et `gui.py` consomment ce helper.

**Tech Stack:** Python 3.12, RapidOCR (`rapidocr-onnxruntime`), Pillow, NumPy, Flask, Tkinter, pytest.

## Global Constraints

- 100 % local / hors-ligne, gratuit, sans installation système supplémentaire.
- Aucune nouvelle dépendance obligatoire dans `requirements.txt` (RapidOCR + Pillow déjà présents).
- Signature de `convert(path)` inchangée : renvoie toujours `(texte, images)`.
- Fidélité mot à mot : ne jamais altérer les caractères renvoyés par l'OCR.
- Formats image acceptés : `.jpg`, `.jpeg`, `.png` uniquement.
- **Le projet n'est PAS un dépôt git.** Les étapes « Commit » supposent `git init` fait au préalable. Si le dépôt n'est pas initialisé, ignorer les étapes de commit (ou lancer `git init` d'abord).

---

## File Structure

- `converters.py` (modifier) — ajout de `_reconstruct_layout`, `image_to_text`, `IMAGE_EXTS`, `output_ext` ; enregistrement dans `CONVERTERS` ; chargement paresseux du modèle latin FR dans `_ocr_image`.
- `app.py` (modifier) — sortie adaptative `.txt`/`.md`, mimetype adapté.
- `gui.py` (modifier) — filtre de fichiers images, nom/filtre d'enregistrement adaptatif.
- `README.md` (modifier) — documenter `models/` (modèle latin FR) et le support images → `.txt`.
- `tests/test_reconstruct_layout.py` (créer) — tests unitaires de la reconstruction spatiale.
- `tests/test_output_ext.py` (créer) — tests du routage d'extension.

---

## Task 1: Helper `output_ext` (routage d'extension)

**Files:**
- Modify: `converters.py` (ajout `IMAGE_EXTS`, `output_ext` ; en tête, près de `CONVERTERS`)
- Test: `tests/test_output_ext.py`

**Interfaces:**
- Produces:
  - `IMAGE_EXTS: set[str]` = `{".jpg", ".jpeg", ".png"}`
  - `output_ext(path: str) -> str` — renvoie `".txt"` si l'extension (insensible à la casse) est dans `IMAGE_EXTS`, sinon `".md"`.

- [ ] **Step 1: Write the failing test**

Créer `tests/test_output_ext.py` :

```python
from converters import output_ext


def test_output_ext_image_returns_txt():
    assert output_ext("photo.jpg") == ".txt"
    assert output_ext("scan.JPEG") == ".txt"
    assert output_ext("capture.png") == ".txt"


def test_output_ext_document_returns_md():
    assert output_ext("rapport.docx") == ".md"
    assert output_ext("slides.pptx") == ".md"
    assert output_ext("livre.pdf") == ".md"


def test_output_ext_unknown_returns_md():
    assert output_ext("notes.txt") == ".md"
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python3 -m pytest tests/test_output_ext.py -v`
Expected: FAIL avec `ImportError` (ou `AttributeError`) : `output_ext` n'existe pas.

- [ ] **Step 3: Write minimal implementation**

Dans `converters.py`, juste avant `CONVERTERS = {...}`, ajouter :

```python
IMAGE_EXTS = {".jpg", ".jpeg", ".png"}


def output_ext(path):
    """Extension de sortie : .txt pour les images, .md pour les documents."""
    ext = os.path.splitext(path)[1].lower()
    return ".txt" if ext in IMAGE_EXTS else ".md"
```

- [ ] **Step 4: Run test to verify it passes**

Run: `python3 -m pytest tests/test_output_ext.py -v`
Expected: PASS (3 tests).

- [ ] **Step 5: Commit**

```bash
git add converters.py tests/test_output_ext.py
git commit -m "feat: helper output_ext pour routage .txt/.md"
```

---

## Task 2: Reconstruction spatiale du texte (`_reconstruct_layout`)

**Files:**
- Modify: `converters.py` (ajout de `_reconstruct_layout`)
- Test: `tests/test_reconstruct_layout.py`

**Interfaces:**
- Consumes: rien (fonction pure).
- Produces:
  - `_reconstruct_layout(ocr_result) -> str`
  - Entrée : `ocr_result` = liste de `[box, text, score]` où `box` est une liste de 4 points `[x, y]` (ordre : haut-gauche, haut-droite, bas-droite, bas-gauche), `text` une chaîne, `score` un float. C'est exactement le format renvoyé par RapidOCR.
  - Sortie : le texte reconstruit. Lignes visuelles triées haut→bas ; segments d'une même ligne triés gauche→droite et séparés par des espaces proportionnels à l'écart horizontal ; ligne vide insérée entre deux lignes visuelles dont l'écart vertical dépasse 1,5× la hauteur médiane. `ocr_result` vide ou `None` → `""`. Les caractères de `text` sont repris tels quels.

**Notes d'implémentation (règles exactes) :**
- Pour une box, `x_left = min(p[0] for p in box)`, `x_right = max(p[0] for p in box)`, `y_top = min(p[1] for p in box)`, `y_bottom = max(p[1] for p in box)`, `hauteur = y_bottom - y_top`, `y_center = (y_top + y_bottom) / 2`.
- `hauteur_med` = médiane des hauteurs de toutes les boîtes (si 0, utiliser 1 pour éviter la division par zéro).
- **Regroupement en lignes visuelles** : parcourir les segments triés par `y_center`. Un segment rejoint la ligne courante si `abs(y_center - y_center_ligne_courante) <= hauteur_med * 0.5` ; sinon il ouvre une nouvelle ligne. `y_center_ligne_courante` = `y_center` du premier segment de la ligne.
- **Tri intra-ligne** : par `x_left` croissant.
- **Espaces horizontaux** entre segment précédent et courant d'une même ligne : `char_w = hauteur_med * 0.5` (approx. largeur d'un caractère) ; `gap = x_left_courant - x_right_precedent` ; `n = max(1, round(gap / char_w))` espaces. (Toujours au moins 1 espace entre deux segments.)
- **Sauts de paragraphe** : entre ligne visuelle i et i+1, si `y_top(i+1) - y_bottom(i) > hauteur_med * 1.5`, insérer une ligne vide (soit `"\n\n"` au lieu de `"\n"`).

- [ ] **Step 1: Write the failing test**

Créer `tests/test_reconstruct_layout.py` :

```python
from converters import _reconstruct_layout


def _box(x_left, y_top, x_right, y_bottom):
    """Construit une box RapidOCR (4 coins) depuis un rectangle."""
    return [
        [x_left, y_top],
        [x_right, y_top],
        [x_right, y_bottom],
        [x_left, y_bottom],
    ]


def test_empty_returns_empty_string():
    assert _reconstruct_layout([]) == ""
    assert _reconstruct_layout(None) == ""


def test_single_line():
    ocr = [[_box(10, 0, 100, 20), "Bonjour", 0.99]]
    assert _reconstruct_layout(ocr) == "Bonjour"


def test_two_lines_top_to_bottom_order():
    # Volontairement dans le désordre : la 2e ligne d'abord.
    ocr = [
        [_box(0, 40, 90, 60), "Deuxieme", 0.9],
        [_box(0, 0, 90, 20), "Premiere", 0.9],
    ]
    assert _reconstruct_layout(ocr) == "Premiere\nDeuxieme"


def test_word_fidelity_accents_preserved():
    ocr = [[_box(0, 0, 90, 20), "éàçÉÈ", 0.9]]
    assert _reconstruct_layout(ocr) == "éàçÉÈ"


def test_columns_same_line_left_to_right():
    # Deux colonnes sur la même ligne visuelle (même y).
    ocr = [
        [_box(200, 0, 260, 20), "Droite", 0.9],
        [_box(0, 0, 60, 20), "Gauche", 0.9],
    ]
    result = _reconstruct_layout(ocr)
    assert result.startswith("Gauche")
    assert result.endswith("Droite")
    assert "\n" not in result  # même ligne visuelle
    assert "  " in result  # écart -> plusieurs espaces


def test_paragraph_break_on_large_vertical_gap():
    # hauteur ~20 ; écart vertical de 60 (> 1.5 * 20) -> ligne vide.
    ocr = [
        [_box(0, 0, 90, 20), "Para1", 0.9],
        [_box(0, 80, 90, 100), "Para2", 0.9],
    ]
    assert _reconstruct_layout(ocr) == "Para1\n\nPara2"
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python3 -m pytest tests/test_reconstruct_layout.py -v`
Expected: FAIL avec `ImportError` : `_reconstruct_layout` n'existe pas.

- [ ] **Step 3: Write minimal implementation**

Dans `converters.py`, ajouter (par ex. juste après `_ocr_image`) :

```python
def _reconstruct_layout(ocr_result):
    """Reconstruit le texte d'une image à partir du résultat RapidOCR.

    ocr_result : liste de [box, text, score]. box = 4 coins [x, y].
    Trie les lignes de haut en bas, les segments d'une même ligne de gauche
    à droite (avec espaces proportionnels à l'écart), et insère une ligne
    vide sur les grands écarts verticaux. Les caractères ne sont pas altérés.
    """
    if not ocr_result:
        return ""

    segments = []
    for box, text, _score in ocr_result:
        xs = [p[0] for p in box]
        ys = [p[1] for p in box]
        x_left, x_right = min(xs), max(xs)
        y_top, y_bottom = min(ys), max(ys)
        segments.append(
            {
                "text": text,
                "x_left": x_left,
                "x_right": x_right,
                "y_top": y_top,
                "y_bottom": y_bottom,
                "y_center": (y_top + y_bottom) / 2,
                "height": y_bottom - y_top,
            }
        )

    heights = sorted(s["height"] for s in segments)
    mid = len(heights) // 2
    if len(heights) % 2:
        h_med = heights[mid]
    else:
        h_med = (heights[mid - 1] + heights[mid]) / 2
    if h_med <= 0:
        h_med = 1
    char_w = h_med * 0.5

    # Regroupement en lignes visuelles.
    segments.sort(key=lambda s: s["y_center"])
    lines = []
    current = []
    line_center = None
    for seg in segments:
        if current and abs(seg["y_center"] - line_center) <= h_med * 0.5:
            current.append(seg)
        else:
            if current:
                lines.append(current)
            current = [seg]
            line_center = seg["y_center"]
    if current:
        lines.append(current)

    # Rendu ligne par ligne.
    out_lines = []
    line_bounds = []  # (y_top_min, y_bottom_max) par ligne
    for line in lines:
        line.sort(key=lambda s: s["x_left"])
        parts = []
        prev_right = None
        for seg in line:
            if prev_right is not None:
                gap = seg["x_left"] - prev_right
                n = max(1, round(gap / char_w))
                parts.append(" " * n)
            parts.append(seg["text"])
            prev_right = seg["x_right"]
        out_lines.append("".join(parts))
        line_bounds.append(
            (min(s["y_top"] for s in line), max(s["y_bottom"] for s in line))
        )

    # Assemblage avec sauts de paragraphe.
    result = []
    for i, text in enumerate(out_lines):
        if i > 0:
            gap_v = line_bounds[i][0] - line_bounds[i - 1][1]
            result.append("\n\n" if gap_v > h_med * 1.5 else "\n")
        result.append(text)
    return "".join(result)
```

- [ ] **Step 4: Run test to verify it passes**

Run: `python3 -m pytest tests/test_reconstruct_layout.py -v`
Expected: PASS (6 tests).

- [ ] **Step 5: Commit**

```bash
git add converters.py tests/test_reconstruct_layout.py
git commit -m "feat: reconstruction spatiale du texte OCR (_reconstruct_layout)"
```

---

## Task 3: Chargement du modèle latin FR (repli) dans `_ocr_image`

**Files:**
- Modify: `converters.py:22-42` (bloc `_ocr_engine` + `_ocr_image`)

**Interfaces:**
- Consumes: `_reconstruct_layout` (Task 2) — non, pas encore ; c'est `image_to_text` (Task 4) qui l'utilisera.
- Produces: `_ocr_image(png_bytes)` inchangé en signature (renvoie toujours du texte joint par `\n`, utilisé par le repli PDF existant). Le seul changement : l'instanciation de `RapidOCR` tente le modèle latin FR si `models/latin_rec.onnx` + `models/latin_dict.txt` existent, sinon repli par défaut avec avertissement.

**Note :** Cette tâche n'a pas de test unitaire dédié (dépend du binaire OCR et du réseau/modèles). Vérification manuelle décrite à l'étape 3. Le comportement de repli ne doit PAS casser l'OCR PDF existant.

- [ ] **Step 1: Modifier l'instanciation de RapidOCR**

Remplacer, dans `converters.py`, le bloc actuel :

```python
# Moteur OCR chargé paresseusement (le premier appel initialise les modèles).
_ocr_engine = None


def _ocr_image(png_bytes):
    """Lance l'OCR sur une image PNG et renvoie le texte détecté."""
    global _ocr_engine
    if _ocr_engine is None:
        from rapidocr_onnxruntime import RapidOCR

        _ocr_engine = RapidOCR()
```

par :

```python
# Moteur OCR chargé paresseusement (le premier appel initialise les modèles).
_ocr_engine = None

# Modèle de reconnaissance latin (français) optionnel : déposer ces fichiers
# dans models/ pour une bonne précision sur les accents. Sinon, repli sur le
# modèle par défaut (orienté EN/ZH). Voir README.
_MODELS_DIR = os.path.join(os.path.dirname(__file__), "models")
_LATIN_REC = os.path.join(_MODELS_DIR, "latin_rec.onnx")
_LATIN_DICT = os.path.join(_MODELS_DIR, "latin_dict.txt")


def _make_ocr_engine():
    """Instancie RapidOCR avec le modèle latin FR si présent, sinon par défaut."""
    from rapidocr_onnxruntime import RapidOCR

    if os.path.isfile(_LATIN_REC) and os.path.isfile(_LATIN_DICT):
        return RapidOCR(rec_model_path=_LATIN_REC, rec_keys_path=_LATIN_DICT)

    print(
        "[OCR] Modèle latin FR absent (models/latin_rec.onnx + latin_dict.txt) : "
        "repli sur le modèle par défaut. Les accents peuvent être imprécis. "
        "Voir README pour activer la précision française."
    )
    return RapidOCR()


def _ocr_image(png_bytes):
    """Lance l'OCR sur une image PNG et renvoie le texte détecté (lignes joint par \\n)."""
    global _ocr_engine
    if _ocr_engine is None:
        _ocr_engine = _make_ocr_engine()
```

Laisser le reste de `_ocr_image` (les lignes `import numpy...` jusqu'au `return`) **inchangé**.

- [ ] **Step 2: Vérifier que rien n'est cassé côté import**

Run: `python3 -c "import converters; print('import OK')"`
Expected: `import OK` (l'import ne charge pas RapidOCR, donc pas d'erreur même si le module OCR n'est pas installé).

- [ ] **Step 3: Vérification manuelle (si RapidOCR installé)**

Si l'environnement a `rapidocr-onnxruntime` : lancer une conversion PDF scanné existante et confirmer qu'elle fonctionne toujours (repli). Sinon, noter que la vérification OCR se fera à la Task 6.

- [ ] **Step 4: Commit**

```bash
git add converters.py
git commit -m "feat: chargement optionnel du modèle latin FR pour l'OCR"
```

---

## Task 4: `image_to_text` + enregistrement dans `CONVERTERS`

**Files:**
- Modify: `converters.py` (ajout `image_to_text` ; ajout des entrées image dans `CONVERTERS`)

**Interfaces:**
- Consumes:
  - `_reconstruct_layout(ocr_result)` (Task 2)
  - `_make_ocr_engine()` / `_ocr_engine` (Task 3)
- Produces:
  - `image_to_text(path) -> tuple[str, list]` — ouvre l'image, lance l'OCR, renvoie `(_reconstruct_layout(result), [])`.
  - `CONVERTERS` contient désormais `".jpg"`, `".jpeg"`, `".png"` → `image_to_text`.

**Note :** Pas de test unitaire dédié à `image_to_text` (dépend du binaire OCR). La logique testable (`_reconstruct_layout`) l'est déjà en Task 2. Vérification manuelle en Task 6.

- [ ] **Step 1: Implémenter `image_to_text`**

Dans `converters.py`, ajouter (après `_reconstruct_layout`) :

```python
# --------------------------------------------------------------------------- #
# IMAGE (jpg/jpeg/png) -> texte brut
# --------------------------------------------------------------------------- #
def image_to_text(path):
    """Convertit une image en texte brut via OCR, avec fidélité spatiale.

    Renvoie ``(texte, [])`` : pas d'images extraites.
    """
    global _ocr_engine
    if _ocr_engine is None:
        _ocr_engine = _make_ocr_engine()

    import numpy as np
    from PIL import Image

    img = Image.open(path).convert("RGB")
    result, _ = _ocr_engine(np.array(img))
    return _reconstruct_layout(result), []
```

- [ ] **Step 2: Enregistrer les extensions image dans `CONVERTERS`**

Remplacer le dict `CONVERTERS` existant par :

```python
CONVERTERS = {
    ".docx": docx_to_markdown,
    ".pptx": pptx_to_markdown,
    ".pdf": pdf_to_markdown,
    ".jpg": image_to_text,
    ".jpeg": image_to_text,
    ".png": image_to_text,
}
```

- [ ] **Step 3: Vérifier l'import et la présence des extensions**

Run: `python3 -c "from converters import CONVERTERS; print(sorted(CONVERTERS))"`
Expected: `['.docx', '.jpeg', '.jpg', '.md'...]` → précisément `['.docx', '.jpeg', '.jpg', '.pdf', '.png', '.pptx']`.

- [ ] **Step 4: Vérifier la cohérence des tests existants**

Run: `python3 -m pytest tests/ -v`
Expected: PASS (tests des Tasks 1 et 2 toujours verts).

- [ ] **Step 5: Commit**

```bash
git add converters.py
git commit -m "feat: image_to_text + enregistrement jpg/jpeg/png dans CONVERTERS"
```

---

## Task 5: Sortie adaptative web (`app.py`)

**Files:**
- Modify: `app.py:27` (import), `app.py:86` (nom de sortie), `app.py:104-105` (`.mdname`), `app.py:128-160` (download mimetype)

**Interfaces:**
- Consumes: `output_ext(path)` (Task 1), `convert`, `CONVERTERS`.
- Produces: comportement web produisant `.txt` pour les images, `.md` pour les documents.

**Note :** Pas de test automatisé (Flask + OCR). Vérification manuelle à l'étape finale.

- [ ] **Step 1: Importer `output_ext`**

Remplacer `app.py:27` :

```python
from converters import CONVERTERS, convert
```

par :

```python
from converters import CONVERTERS, convert, output_ext
```

- [ ] **Step 2: Nom de sortie adaptatif**

Remplacer, dans `convert_route`, la ligne :

```python
    md_name = os.path.splitext(filename)[0] + ".md"
```

par :

```python
    out_name = os.path.splitext(filename)[0] + output_ext(saved_path)
```

Puis remplacer toutes les utilisations suivantes de `md_name` dans cette fonction par `out_name` :
- `with open(os.path.join(job_dir, md_name), ...)` → `out_name`
- l'écriture de `.mdname` : garder le fichier `.mdname` mais y écrire `out_name` :

```python
    # Mémorise le nom du fichier de sortie pour les routes de téléchargement.
    with open(os.path.join(job_dir, ".mdname"), "w", encoding="utf-8") as fh:
        fh.write(out_name)
```

- dans `render_template(... md_name=md_name ...)` → `md_name=out_name` (on garde la variable de template `md_name` telle quelle pour ne pas toucher `result.html`).

- [ ] **Step 3: Mimetype de téléchargement adaptatif**

Dans la route `download`, après avoir lu `md_name` depuis `.mdname`, remplacer le premier `send_file` (cas sans images) :

```python
    if not has_images:
        return send_file(
            os.path.join(job_dir, md_name),
            mimetype="text/markdown",
            as_attachment=True,
            download_name=md_name,
        )
```

par :

```python
    if not has_images:
        mimetype = "text/plain" if md_name.lower().endswith(".txt") else "text/markdown"
        return send_file(
            os.path.join(job_dir, md_name),
            mimetype=mimetype,
            as_attachment=True,
            download_name=md_name,
        )
```

(Les images sortent en `.txt` sans image extraite → toujours ce chemin ; le chemin ZIP reste réservé aux documents avec images.)

- [ ] **Step 4: Vérifier l'import de l'app**

Run: `python3 -c "import app; print('app OK')"`
Expected: `app OK`.

- [ ] **Step 5: Vérification manuelle**

Lancer `python3 app.py`, uploader une image `.png`/`.jpg`, confirmer : aperçu du texte, bouton « Télécharger .md » qui télécharge bien un `.txt` (nom `<image>.txt`, contenu texte). Confirmer qu'un `.docx` produit toujours un `.md`.

- [ ] **Step 6: Commit**

```bash
git add app.py
git commit -m "feat: sortie web adaptative .txt/.md pour les images"
```

---

## Task 6: Sortie adaptative bureau (`gui.py`)

**Files:**
- Modify: `gui.py:14` (import), `gui.py:17-23` (`FILETYPES`), `gui.py:175-206` (`save_result`)

**Interfaces:**
- Consumes: `output_ext(path)` (Task 1), `convert`, `CONVERTERS`.
- Produces: fenêtre bureau enregistrant `.txt` pour les images, `.md` pour les documents.

- [ ] **Step 1: Importer `output_ext`**

Remplacer `gui.py:14` :

```python
from converters import CONVERTERS, convert
```

par :

```python
from converters import CONVERTERS, convert, output_ext
```

- [ ] **Step 2: Ajouter les images au sélecteur de fichiers**

Remplacer le bloc `FILETYPES` (`gui.py:17-23`) par :

```python
FILETYPES = [
    ("Fichiers supportés", " ".join(f"*{e}" for e in ALLOWED)),
    ("Word (.docx)", "*.docx"),
    ("PowerPoint (.pptx)", "*.pptx"),
    ("PDF (.pdf)", "*.pdf"),
    ("Images (.jpg .jpeg .png)", "*.jpg *.jpeg *.png"),
    ("Tous les fichiers", "*.*"),
]
```

(La première entrée « Fichiers supportés » inclut automatiquement les images car `ALLOWED = sorted(CONVERTERS.keys())` les contient déjà.)

- [ ] **Step 3: Enregistrement adaptatif dans `save_result`**

Dans `save_result`, remplacer :

```python
        default = os.path.splitext(os.path.basename(self.source_path))[0] + ".md"
        out_path = filedialog.asksaveasfilename(
            title="Enregistrer le Markdown",
            defaultextension=".md",
            initialfile=default,
            filetypes=[("Markdown", "*.md"), ("Tous les fichiers", "*.*")],
        )
```

par :

```python
        ext = output_ext(self.source_path)
        default = os.path.splitext(os.path.basename(self.source_path))[0] + ext
        if ext == ".txt":
            title = "Enregistrer le texte"
            filetypes = [("Texte", "*.txt"), ("Tous les fichiers", "*.*")]
        else:
            title = "Enregistrer le Markdown"
            filetypes = [("Markdown", "*.md"), ("Tous les fichiers", "*.*")]
        out_path = filedialog.asksaveasfilename(
            title=title,
            defaultextension=ext,
            initialfile=default,
            filetypes=filetypes,
        )
```

Le reste de `save_result` (écriture du fichier, dossier images) reste inchangé : pour une image `self.images` est `[]`, donc aucun dossier `images/` n'est créé.

- [ ] **Step 4: Vérifier l'import**

Run: `python3 -c "import gui; print('gui OK')"`
Expected: `gui OK` (Tkinter disponible requis ; si `DISPLAY` absent, l'import du module reste OK car la fenêtre n'est créée que dans `__main__`).

- [ ] **Step 5: Vérification manuelle (si environnement graphique)**

Lancer `python3 gui.py`, choisir une image, convertir, « Enregistrer » → confirmer nom par défaut `<image>.txt` et contenu texte. Choisir un `.docx` → confirmer `.md`.

- [ ] **Step 6: Commit**

```bash
git add gui.py
git commit -m "feat: sortie bureau adaptative .txt/.md pour les images"
```

---

## Task 7: Documentation (`README.md`)

**Files:**
- Modify: `README.md`

**Interfaces:** aucune (documentation).

- [ ] **Step 1: Lire le README actuel**

Run: `python3 -c "print(open('README.md', encoding='utf-8').read())"`
(Repérer la section des formats supportés et l'endroit adéquat pour ajouter la précision OCR FR.)

- [ ] **Step 2: Ajouter le support images et la section modèle latin FR**

Ajouter/mettre à jour dans `README.md` :
- Dans la liste des formats : mentionner que `.jpg`, `.jpeg`, `.png` sont convertis en **texte brut `.txt`** par OCR (fidélité spatiale + mot à mot).
- Une nouvelle section :

```markdown
## Précision OCR française (optionnel)

L'OCR des images (et des PDF scannés) utilise RapidOCR. Le modèle de
reconnaissance par défaut est orienté anglais/chinois et peut mal rendre les
accents français.

Pour une bonne précision sur le français, déposez le modèle latin dans un
dossier `models/` à la racine du projet :

- `models/latin_rec.onnx` — modèle de reconnaissance latin (PP-OCRv3/v4 latin)
- `models/latin_dict.txt` — dictionnaire de caractères associé

Ces fichiers proviennent du projet RapidOCR / PaddleOCR (modèles « latin »).
Sans eux, l'application fonctionne quand même (repli sur le modèle par défaut,
avec un avertissement au démarrage de l'OCR).
```

- [ ] **Step 3: Commit**

```bash
git add README.md
git commit -m "docs: support images .txt et modèle latin FR optionnel"
```

---

## Self-Review

**Spec coverage :**
- Moteur OCR + modèle latin FR (configurable + repli) → Task 3, Task 7. ✓
- Reconstruction spatiale + fidélité mot à mot → Task 2. ✓
- Routage `.txt`/`.md` (`output_ext`, `IMAGE_EXTS`, `CONVERTERS`) → Task 1, Task 4. ✓
- Intégration web → Task 5. ✓
- Intégration bureau → Task 6. ✓
- `image_to_text` renvoyant `(texte, [])` → Task 4. ✓
- Dépendances inchangées + README → Task 7. ✓
- Hors périmètre (pas de correction, pas de détection langue, formats limités) → respecté. ✓

**Placeholder scan :** aucun TBD/TODO ; code complet à chaque étape de code. ✓

**Type consistency :**
- `output_ext(path) -> str` cohérent (Tasks 1, 5, 6). ✓
- `_reconstruct_layout(ocr_result) -> str` cohérent (Tasks 2, 4). ✓
- `image_to_text(path) -> (str, list)` cohérent (Task 4, consommé par `convert`). ✓
- `_make_ocr_engine()` / `_ocr_engine` cohérents (Tasks 3, 4). ✓
- Variable de template `md_name` conservée dans `result.html` (Task 5 passe `md_name=out_name`). ✓
