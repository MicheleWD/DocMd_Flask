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
