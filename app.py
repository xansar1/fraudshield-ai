"""Vercel entrypoint. The package must not be called "app": hosts load this file as "app",
and Python would then look for the package inside this file."""
from fraudshield.main import app

__all__ = ["app"]
