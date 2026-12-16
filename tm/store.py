# -*- coding: utf-8 -*-
"""Хранилище задач: загрузка, нормализация, сохранение в JSON."""

import hashlib
import json
import logging
import os
import time
import uuid
from tkinter import messagebox

from tm.config import APP_TITLE, PRIORITIES, STATUSES

logger = logging.getLogger(__name__)


class TaskStore:
    def __init__(self, path):
        self.path = path
        self.tasks = []
        # Fingerprint of the file state that matches self.tasks. None means
        # the file did not exist at that moment.
        self._last_fingerprint = None
        self._load()

    def _file_fingerprint(self):
        try:
            with open(self.path, "rb") as f:
                return hashlib.sha256(f.read()).hexdigest()
        except FileNotFoundError:
            return None
        except OSError:
            logger.warning("Не удалось прочитать файл данных %s", self.path)
            return None

    def _load(self):
        self.tasks = []
        if not os.path.exists(self.path):
            self._last_fingerprint = None
            logger.info("Файл данных не найден: %s — стартуем с пустого списка", self.path)
            return
        try:
            with open(self.path, "rb") as f:
                raw_bytes = f.read()
            fingerprint = hashlib.sha256(raw_bytes).hexdigest()
            data = json.loads(raw_bytes.decode("utf-8"))
            raw = data.get("tasks", []) if isinstance(data, dict) else data
            for item in raw:
                if isinstance(item, dict) and item.get("title"):
                    self.tasks.append(self._normalize(item))
            self._last_fingerprint = fingerprint
            logger.info("Загружено %d задач(а) из %s", len(self.tasks), self.path)
        except (OSError, ValueError) as exc:
            logger.exception("Ошибка чтения файла данных %s", self.path)
            backup = self.path + ".bak"
            try:
                os.replace(self.path, backup)
            except OSError:
                logger.warning("Не удалось создать бэкап %s", backup)
            self._last_fingerprint = None
            messagebox.showwarning(
                APP_TITLE,
                "Не удалось прочитать файл данных:\n%s\n\n"
                "Файл сохранён как %s.\nНачинаем с пустого списка." % (exc, backup),
            )

    def reload_if_changed(self):
        """Перечитать файл, если он изменился на диске извне."""
        if self._file_fingerprint() != self._last_fingerprint:
            logger.info(
                "Файл данных %s изменился на диске — перечитываю его", self.path
            )
            self._load()
            return True
        return False

    @staticmethod
    def _normalize(item):
        tags = [str(x).strip() for x in (item.get("tags") or []) if str(x).strip()]
        return {
            "id": str(item.get("id") or uuid.uuid4().hex),
            "title": str(item.get("title", "")),
            "description": str(item.get("description", "")),
            "priority": item.get("priority") if item.get("priority") in PRIORITIES else "Средний",
            "tags": tags,
            "status": item.get("status") if item.get("status") in STATUSES else STATUSES[0],
            "due": item.get("due") if isinstance(item.get("due"), str) else "",
            "created": float(item.get("created", time.time())),
        }

    def save(self):
        current = self._file_fingerprint()
        if current != self._last_fingerprint:
            # The file on disk changed while the app was running (replaced,
            # cleared or deleted by hand). Never overwrite it with the stale
            # in-memory copy: reload the current file instead.
            logger.warning(
                "Файл данных %s изменён на диске извне — перезапись отменена, "
                "загружаю текущее содержимое файла", self.path
            )
            self._load()
            return False
        tmp = self.path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump({"version": 1, "tasks": self.tasks}, f, ensure_ascii=False, indent=2)
        os.replace(tmp, self.path)
        self._last_fingerprint = self._file_fingerprint()
        logger.info("Сохранено %d задач(а) в %s", len(self.tasks), self.path)
        return True

    def all_tags(self):
        tags, seen = [], set()
        for task in self.tasks:
            for tag in task["tags"]:
                if tag not in seen:
                    seen.add(tag)
                    tags.append(tag)
        return tags