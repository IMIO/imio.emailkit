Load `imio.recipe.emailkit` with zc.buildout 6 when a develop egg declares the
`imio` namespace in the `pkg_resources` style, as `imio.pyutils` and
`imio.helpers` do. zc.buildout 6 processes the `-nspkg.pth` file of each develop
egg, which puts `imio` in `sys.modules` with a `__path__` that holds only that
egg, so loading the recipe failed with
`ModuleNotFoundError: No module named 'imio.recipe'`. The buildout entry point is
now a top-level `imio_recipe_emailkit` module, which adds the `imio` directory of
the recipe to that `__path__` before it imports the recipe.
