"""File tagging and categorization for PDF Duplicate Finder.

Tags are stored per absolute file path in ``config/tags.json``.
"""
import json
import logging
import os
import threading
from pathlib import Path
from typing import Dict, List

logger = logging.getLogger(__name__)


class TagStore:
    """Persistent per-file tag store backed by a JSON file."""

    def __init__(self, store_path: str = None):
        """Initialize the tag store.

        Args:
            store_path: Path to the JSON file (defaults to config/tags.json
                under the project root).
        """
        if store_path is None:
            store_path = str(
                Path(__file__).resolve().parents[2] / 'config' / 'tags.json'
            )
        self.store_path = store_path
        self._lock = threading.RLock()
        self._tags: Dict[str, List[str]] = {}
        self._load()

    def _load(self) -> None:
        """Load tags from disk."""
        try:
            if os.path.isfile(self.store_path):
                with open(self.store_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                if isinstance(data, dict):
                    self._tags = {
                        str(k): [str(t) for t in v]
                        for k, v in data.items() if isinstance(v, list)
                    }
        except Exception as e:
            logger.error(f"Failed to load tags: {e}")
            self._tags = {}

    def _save(self) -> None:
        """Persist tags to disk."""
        try:
            os.makedirs(os.path.dirname(self.store_path), exist_ok=True)
            with open(self.store_path, 'w', encoding='utf-8') as f:
                json.dump(self._tags, f, ensure_ascii=False, indent=2)
        except Exception as e:
            logger.error(f"Failed to save tags: {e}")

    @staticmethod
    def _key(file_path: str) -> str:
        return os.path.normpath(file_path)

    def get_tags(self, file_path: str) -> List[str]:
        """Return the list of tags for a file."""
        with self._lock:
            return list(self._tags.get(self._key(file_path), []))

    def add_tag(self, file_path: str, tag: str) -> None:
        """Add a tag to a file (no duplicates)."""
        tag = tag.strip()
        if not tag:
            return
        with self._lock:
            key = self._key(file_path)
            tags = self._tags.setdefault(key, [])
            if tag not in tags:
                tags.append(tag)
                self._save()

    def remove_tag(self, file_path: str, tag: str) -> None:
        """Remove a tag from a file."""
        with self._lock:
            key = self._key(file_path)
            if key in self._tags and tag in self._tags[key]:
                self._tags[key].remove(tag)
                if not self._tags[key]:
                    del self._tags[key]
                self._save()

    def set_tags(self, file_path: str, tags: List[str]) -> None:
        """Replace all tags of a file."""
        with self._lock:
            key = self._key(file_path)
            clean = [t.strip() for t in tags if t and t.strip()]
            if clean:
                self._tags[key] = clean
            else:
                self._tags.pop(key, None)
            self._save()

    def files_with_tag(self, tag: str) -> List[str]:
        """Return all file paths carrying the given tag."""
        with self._lock:
            return [k for k, v in self._tags.items() if tag in v]

    def all_tags(self) -> List[str]:
        """Return all distinct tags in the store."""
        with self._lock:
            tags = {t for v in self._tags.values() for t in v}
            return sorted(tags)


# Shared singleton used by the UI
tag_store = TagStore()
