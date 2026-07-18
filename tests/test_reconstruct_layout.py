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
