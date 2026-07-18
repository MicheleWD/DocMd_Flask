# Document → Markdown

Mini application web et bureau qui convertit des fichiers **`.pdf`**, **`.pptx`**
et **`.docx`** en Markdown (`.md`), et des images **`.jpg`**, **`.jpeg`**,
**`.png`** en texte brut (`.txt`) par OCR.

## Installation

```bash
pip install -r requirements.txt
```

## Lancement

Deux interfaces sont disponibles, basées sur la **même** logique de conversion
(`converters.py`).

### Application bureau (Tkinter)

```bash
python gui.py
```

Une fenêtre s'ouvre : **Choisir un fichier** → **Convertir** → aperçu du
Markdown → **Enregistrer le .md** (ou *Copier*). S'il y a des images, elles
sont écrites dans un dossier `images/` à côté du `.md`. La conversion tourne
dans un thread, l'interface ne se fige donc pas pendant l'OCR.

### Application web (Flask)

```bash
python app.py
```

Puis ouvre http://127.0.0.1:5000 dans ton navigateur.

## Utilisation

1. Dépose (ou choisis) un fichier `.pdf`, `.pptx`, `.docx`, ou une image
   `.jpg` / `.jpeg` / `.png`.
2. **Aperçu** : affiche le Markdown avec un bouton « Copier » et « Télécharger ».
3. **Télécharger .md** : récupère directement le fichier converti.

## Ce qui est géré

| Format  | Conversion                                                                 |
|---------|----------------------------------------------------------------------------|
| `.docx` | Titres (Heading N → `#`), listes, tableaux, paragraphes, **images**        |
| `.pptx` | Une section par diapositive, titre → `###`, puces, tableaux, **images**    |
| `.pdf`  | Texte par page (`## Page N`), tableaux, **images**, **OCR** si scanné      |
| `.jpg` / `.jpeg` / `.png` | **OCR** → texte brut (`.txt`), disposition reconstruite (ordre de lecture, colonnes) |

### Images

Les images intégrées sont extraites et référencées dans le Markdown
(`![](images/nom.png)`). Quand le résultat contient des images, le
téléchargement est un **`.zip`** (le `.md` + le dossier `images/`) ; sinon
c'est le `.md` seul. L'aperçu affiche une galerie des images extraites.

### OCR (PDF scannés)

Pour une page PDF **sans couche texte** (document scanné), la page est rendue
en image puis passée à l'OCR ([RapidOCR](https://github.com/RapidAI/RapidOCR),
moteur autonome — aucun binaire externe à installer). Le texte reconnu est
ajouté sous un commentaire `<!-- texte extrait par OCR -->`.

### Précision OCR française (optionnel)

L'OCR (images et PDF scannés) utilise RapidOCR. Le modèle de reconnaissance
par défaut est orienté anglais/chinois et peut mal rendre les accents
français.

Pour une bonne précision sur le français, déposez le modèle **latin PP-OCRv5**
dans un dossier `models/` à la racine du projet :

- `models/latin_rec.onnx` — modèle de reconnaissance latin (PP-OCRv5)
- `models/latin_dict.txt` — dictionnaire de caractères associé

Téléchargement (depuis le dépôt officiel RapidAI sur ModelScope) :

```bash
mkdir -p models
curl -L -o models/latin_rec.onnx \
  "https://www.modelscope.cn/models/RapidAI/RapidOCR/resolve/master/onnx/PP-OCRv5/rec/latin_PP-OCRv5_rec_mobile.onnx"
curl -L -o models/latin_dict.txt \
  "https://www.modelscope.cn/models/RapidAI/RapidOCR/resolve/master/paddle/PP-OCRv5/rec/latin_PP-OCRv5_rec_mobile/ppocrv5_latin_dict.txt"
```

Ces fichiers proviennent du projet RapidOCR / PaddleOCR (modèle « latin »).
Le modèle **PP-OCRv5** restitue correctement les accents français
(`é è à ç ê û ë`, `€`, etc.) ; le modèle latin PP-OCRv3 plus ancien reste
imprécis sur certains accents et n'est pas recommandé.

Sans ces fichiers, l'application fonctionne quand même : repli automatique sur
le modèle par défaut (accents souvent supprimés), avec un avertissement
affiché au premier appel de l'OCR.

## Structure

```
converters.py     # conversion par format (+ extraction images + OCR) — partagé
gui.py            # application bureau Tkinter
app.py            # serveur Flask + routes (convert, download, image)
templates/        # interface web (index + résultat)
uploads/          # fichiers reçus côté web (supprimés juste après conversion)
outputs/<id>/     # résultat web de chaque conversion : .md (+ images/) ou .txt
models/           # (optionnel) modèle OCR latin FR : latin_rec.onnx + latin_dict.txt
```

## Notes

- Le `.doc` binaire (ancien Word) n'est **pas** supporté, uniquement `.docx`.
- Les fichiers envoyés sont supprimés du serveur juste après la conversion ;
  les résultats restent dans `outputs/<id>/` (à purger périodiquement si besoin).
- Taille maximale d'upload : 64 Mo (modifiable dans `app.py`).
- Le premier appel OCR initialise les modèles (léger délai au démarrage).
```
