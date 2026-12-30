"""Wire digest and scheduler loggers to stderr for OpenShift ``oc logs``."""

from __future__ import annotations

import logging
import sys

_DIGEST_STDERR = "digest_stderr"
_LOG_FORMAT = "%(asctime)s %(levelname)s %(name)s %(message)s"
_LOGGER_NAMES = (
    "libs.mail_reports",
    "libs.reports.email",
    "libs.refresh",
    "apscheduler",
)
_CONFIGURED = False


def configure_digest_logging() -> None:
    """Attach a stderr handler to digest-related loggers (idempotent)."""
    global _CONFIGURED
    if _CONFIGURED:
        return

    formatter = logging.Formatter(_LOG_FORMAT)
    for name in _LOGGER_NAMES:
        logger = logging.getLogger(name)
        logger.setLevel(logging.INFO)
        if any(getattr(h, _DIGEST_STDERR, False) for h in logger.handlers):
            continue
        handler = logging.StreamHandler(sys.stderr)
        setattr(handler, _DIGEST_STDERR, True)
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        logger.propagate = False

    _CONFIGURED = True