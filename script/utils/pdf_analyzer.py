"""Advanced PDF analysis: visual similarity, password detection, combined scoring."""
import logging
from typing import Optional

import numpy as np
import pymupdf

logger = logging.getLogger(__name__)

RENDER_MATRIX = pymupdf.Matrix(1.0, 1.0)


def is_password_protected(file_path: str) -> bool:
    """Check if a PDF requires a password to be opened.

    Args:
        file_path: Path to the PDF file.

    Returns:
        True if the file is encrypted and cannot be opened without a password.
    """
    try:
        with pymupdf.open(file_path) as doc:
            return bool(doc.needs_pass)
    except Exception:
        return False


def try_authenticate(file_path: str, password: str) -> bool:
    """Check if a password unlocks the given PDF.

    Args:
        file_path: Path to the PDF file.
        password: Password candidate.

    Returns:
        True if the password decrypts the document.
    """
    try:
        with pymupdf.open(file_path) as doc:
            if doc.needs_pass:
                return doc.authenticate(password) > 0
            return True
    except Exception:
        return False


def _phash(gray: np.ndarray, hash_size: int = 8, highfreq: int = 4) -> np.ndarray:
    """Compute a perceptual hash of a grayscale image using DCT.

    Args:
        gray: Grayscale image as a numpy array.
        hash_size: Side of the square hash, in bits.
        highfreq: High-frequency factor for the DCT input size.

    Returns:
        Boolean numpy array of shape (hash_size, hash_size).
    """
    import cv2
    img_size = hash_size * highfreq
    resized = cv2.resize(gray, (img_size, img_size))
    dct = cv2.dct(resized.astype(np.float32))
    low = dct[:hash_size, :hash_size]
    med = np.median(low)
    return low > med


class PDFAnalyzer:
    """Content-based PDF analysis beyond plain text comparison.

    Provides perceptual (visual) hashing of rendered pages and a combined
    similarity score that blends text and visual similarity.
    """

    def __init__(self, text_processor=None, max_pages: int = 3):
        """Initialize the analyzer.

        Args:
            text_processor: Optional TextProcessor for text extraction.
            max_pages: Number of leading pages used for the visual hash.
        """
        self.max_pages = max_pages
        if text_processor is None:
            from .text_processor import TextProcessor
            text_processor = TextProcessor()
        self.text_processor = text_processor

    def visual_hash(self, file_path: str,
                    password: Optional[str] = None) -> Optional[np.ndarray]:
        """Compute a perceptual hash of the first rendered pages.

        Args:
            file_path: Path to the PDF file.
            password: Optional password for encrypted files.

        Returns:
            Boolean numpy array, or None if rendering fails.
        """
        try:
            import cv2
        except ImportError:
            logger.debug("opencv not available for visual hashing")
            return None

        try:
            with pymupdf.open(file_path) as doc:
                if doc.needs_pass:
                    if password is None or not doc.authenticate(password):
                        return None
                phashes = []
                for page_num in range(min(self.max_pages, len(doc))):
                    pix = doc[page_num].get_pixmap(matrix=RENDER_MATRIX, alpha=False)
                    img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(
                        pix.height, pix.width, pix.n
                    )
                    gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY) if pix.n >= 3 else img
                    phashes.append(_phash(gray))
                if not phashes:
                    return None
                # Combine page hashes via majority vote per bit
                return np.mean(np.stack(phashes).astype(np.float64), axis=0) >= 0.5
        except Exception as e:
            logger.warning(f"visual_hash failed for {file_path}: {e}")
            return None

    def visual_similarity(self, hash1: Optional[np.ndarray],
                          hash2: Optional[np.ndarray]) -> float:
        """Compute visual similarity (0.0-1.0) from two perceptual hashes."""
        if hash1 is None or hash2 is None or hash1.shape != hash2.shape:
            return 0.0
        distance = int(np.count_nonzero(hash1 != hash2))
        return 1.0 - (distance / hash1.size)

    def combined_similarity(self, file_a: str, file_b: str,
                            text_weight: float = 0.6) -> float:
        """Blended similarity score combining text and visual content.

        Args:
            file_a: First PDF path.
            file_b: Second PDF path.
            text_weight: Weight of the text similarity in the final score
                (the remainder is the visual similarity weight).

        Returns:
            Similarity score in the range 0.0-1.0.
        """
        text1 = self.text_processor.extract_text(file_a)
        text2 = self.text_processor.extract_text(file_b)
        text_sim = self.text_processor.compare_texts(text1, text2)

        vis_sim = self.visual_similarity(
            self.visual_hash(file_a), self.visual_hash(file_b)
        )
        return (text_weight * text_sim) + ((1.0 - text_weight) * vis_sim)


def render_thumbnail(file_path: str, size: int = 48,
                     password: Optional[str] = None) -> Optional[bytes]:
    """Render the first page of a PDF as PNG bytes for use as a thumbnail.

    Args:
        file_path: Path to the PDF file.
        size: Approximate height in pixels of the thumbnail.
        password: Optional password for encrypted files.

    Returns:
        PNG image bytes, or None on failure.
    """
    try:
        with pymupdf.open(file_path) as doc:
            if doc.needs_pass:
                if password is None or not doc.authenticate(password):
                    return None
            if len(doc) == 0:
                return None
            page = doc[0]
            zoom = size / max(page.rect.height, 1)
            pix = page.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), alpha=False)
            return pix.tobytes("png")
    except Exception as e:
        logger.warning(f"render_thumbnail failed for {file_path}: {e}")
        return None
