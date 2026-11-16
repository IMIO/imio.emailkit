"""zc.buildout entry point of ``imio.recipe.emailkit``.

A develop egg can put ``imio`` in ``sys.modules`` with a fixed
``__path__`` that does not include this distribution. Then
``import imio.recipe`` fails. This module adds the ``imio`` directory
of this distribution to that ``__path__``, then imports the recipe.
"""

import imio
import os


_PORTION = os.path.join(os.path.dirname(os.path.abspath(__file__)), "imio")

# A native namespace package has a dynamic ``__path__``, not a list.
if isinstance(imio.__path__, list) and _PORTION not in imio.__path__:
    imio.__path__.append(_PORTION)

from imio.recipe.emailkit import Recipe  # noqa: E402


__all__ = ["Recipe"]
