"""zc.buildout entry point of ``imio.recipe.emailkit``.

The ``__path__`` of ``imio`` can omit this distribution. Then
``import imio.recipe`` fails. This occurs in two cases:

- A develop egg puts ``imio`` in ``sys.modules`` with a fixed ``__path__``.
- ``imio`` is a native namespace, and a develop egg with an
  ``imio/__init__.py`` file is on ``sys.path``. Then Python does not add
  the new portions of ``imio`` to its ``__path__``.

This module adds the ``imio`` directory of this distribution to that
``__path__``, then imports the recipe.
"""

import imio
import os


_PORTION = os.path.join(os.path.dirname(os.path.abspath(__file__)), "imio")

# A list and the ``__path__`` of a native namespace both have ``append``.
if _PORTION not in imio.__path__:
    imio.__path__.append(_PORTION)

from imio.recipe.emailkit import Recipe  # noqa: E402


__all__ = ["Recipe"]
