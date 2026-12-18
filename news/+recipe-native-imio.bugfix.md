Load `imio.recipe.emailkit` with zc.buildout 6 when `imio` is a native
namespace and a develop egg with an `imio/__init__.py` file, as `imio.helpers`,
is on `sys.path`. Then Python does not add the `imio` directory of the recipe to
`imio.__path__`, so loading the recipe failed with
`ModuleNotFoundError: No module named 'imio.recipe'`. The buildout entry point
now adds this directory to a native namespace too.
