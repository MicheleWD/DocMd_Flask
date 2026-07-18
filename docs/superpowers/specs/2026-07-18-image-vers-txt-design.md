# Conversion image (jpg/jpeg/png) → texte brut (.txt)

Date : 2026-07-18

## Objectif

Ajouter à l'application (web Flask + bureau Tkinter) la conversion d'une image
`.jpg` / `.jpeg` / `.png` en **texte brut `.txt`**, de façon la plus **exacte**
possible selon deux axes :

- **Fidélité mot à mot** : les caractères reconnus par l'OCR ne sont jamais
  altérés (pas de nettoyage, correction ou normalisation).
- **Fidélité spatiale** : la disposition visuelle du texte (ordre de lecture,
  colonnes, sauts de paragraphe) est reconstruite à partir des positions
  détectées.

## Contraintes

- 100 % local / hors-ligne, gratuit, sans installation système supplémentaire.
- Réutiliser le moteur OCR déjà présent : **RapidOCR** (`rapidocr-onnxruntime`).
- Signature de `convert(path)` inchangée : renvoie toujours `(texte, images)`.
- Aucune nouvelle dépendance obligatoire dans `requirements.txt`.

## Moteur OCR — précision française (configurable + repli)

RapidOCR sépare **détection** (indépendante de la langue) et **reconnaissance
(rec)** (dépendante de la langue). Le modèle rec par défaut est orienté
chinois/anglais et se trompe sur les accents français.

Approche retenue : **modèle latin FR optionnel avec repli automatique**.

- Un dossier `models/` à la racine du projet peut contenir :
  - `latin_rec.onnx` — modèle de reconnaissance latin (PP-OCRv3/v4 latin),
  - `latin_dict.txt` — dictionnaire de caractères associé.
- Au premier appel OCR :
  - si les deux fichiers existent → RapidOCR est instancié avec le modèle latin
    (précision FR, accents corrects) ;
  - sinon → RapidOCR par défaut, avec un avertissement (log/print) indiquant
    comment obtenir la précision FR.
- Le README documentera où récupérer ces deux fichiers.

Ce repli garantit que le code fonctionne immédiatement, et devient « exact FR »
dès que les fichiers latin sont déposés — sans installation système.

## Reconstruction spatiale + fidélité mot à mot

Nouvelle fonction `image_to_text(path)` dans `converters.py`, renvoyant
`(texte, [])` (pas d'images extraites).

RapidOCR renvoie une liste de `[box, texte, score]`, où `box` = 4 coins
`(x, y)` de la ligne détectée. Algorithme :

1. Pour chaque ligne détectée, calculer :
   - `y_top` (haut de la boîte), `x_left` (gauche), `hauteur` de la boîte.
2. **Regroupement en lignes visuelles** : deux segments appartiennent à la même
   ligne si leurs plages verticales se chevauchent (tolérance ≈ moitié de la
   hauteur médiane). Gère le texte côte à côte / colonnes.
3. **Tri** : groupes de haut en bas (`y` croissant), puis à l'intérieur d'un
   groupe de gauche à droite (`x` croissant).
4. **Espacement horizontal** : entre deux segments d'une même ligne visuelle,
   insérer un séparateur ; le nombre d'espaces est proportionnel à l'écart `x`
   (approché via une largeur de caractère estimée) pour rendre les colonnes
   lisibles.
5. **Sauts de paragraphe** : si l'écart vertical entre deux lignes visuelles
   dépasse ~1,5× la hauteur médiane, insérer une ligne vide.

Les caractères de chaque segment sont repris **tels quels** — aucune
transformation (fidélité mot à mot).

Cas limite : si l'OCR ne renvoie rien, `image_to_text` renvoie `("", [])`.

## Routage de la sortie (adaptatif .txt / .md)

- `converters.py` :
  - `IMAGE_EXTS = {".jpg", ".jpeg", ".png"}`.
  - `image_to_text` enregistré dans `CONVERTERS` pour ces extensions.
  - Nouvelle fonction `output_ext(path)` → `".txt"` si l'entrée est une image,
    sinon `".md"`.
- `convert(path)` : signature inchangée. Pour une image, `images == []`.

## Intégration web (`app.py` + templates)

- `ALLOWED` dérive déjà de `CONVERTERS` → inclut automatiquement les images.
- Le nom de sortie devient
  `out_name = os.path.splitext(filename)[0] + output_ext(saved_path)`
  (remplace l'actuel `md_name` codé en `.md`).
- Le fichier `.mdname` conserve le nom de sortie (renommage interne possible en
  `.outname`, sans impact utilisateur).
- Aperçu : le `<textarea>` existant affiche le `.txt` sans changement.
- Téléchargement : pas d'images → pas de zip (déjà géré). Mimetype adapté :
  `text/plain` pour `.txt`, `text/markdown` pour `.md`.
- `index.html` : `accept` se met à jour automatiquement ; ajuster le texte
  d'aide pour mentionner « images → .txt ».

## Intégration bureau (`gui.py`)

- `FILETYPES` : ajouter « Images (.jpg .jpeg .png) ».
- `save_result()` : nom par défaut et filtre d'enregistrement basés sur
  `output_ext(self.source_path)` (`.txt` pour une image, `.md` sinon).
- Thread de conversion, aperçu et copie : inchangés.

## Dépendances & documentation

- `requirements.txt` : inchangé (RapidOCR + Pillow déjà présents).
- `README.md` : documenter le dossier `models/` (fichiers latin FR, source,
  comportement de repli) et la prise en charge des images → `.txt`.

## Hors périmètre (YAGNI)

- Correction orthographique / post-traitement du texte OCR.
- Détection automatique de langue.
- Formats d'image autres que jpg/jpeg/png.
- Double sortie simultanée (.txt et .md) pour une même image.

## Critères de réussite

- Convertir une image jpg/jpeg/png produit un `.txt` téléchargeable (web) et
  enregistrable (bureau).
- Le texte respecte l'ordre de lecture et sépare visuellement les colonnes.
- Les caractères ne sont pas altérés par rapport à ce que renvoie l'OCR.
- Avec les fichiers latin présents, les accents français sont correctement
  reconnus ; sans eux, l'app fonctionne toujours (repli + avertissement).
- Les conversions docx/pptx/pdf existantes restent identiques.
