from agent_pdf import PDFAgent, PDFRunner, __version__


def test_version_present() -> None:
    """Package should expose a non-empty version string."""

    assert __version__


def test_public_exports_available() -> None:
    """Primary public exports should be importable from package root."""

    assert PDFAgent is not None
    assert PDFRunner is not None
