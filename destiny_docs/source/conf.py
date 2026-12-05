# Copyright © 2026 CCP ehf.

# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'Destiny Architecture and Source Reference'
copyright = '2026, CCP Games'
author = 'CCP Games'
release = ''

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = ['sphinx.ext.autodoc',
              'breathe',
              'myst_parser']

source_suffix = {
    '.rst': 'restructuredtext',
    '.txt': 'markdown',
    '.md': 'markdown',
}

breathe_default_project = "destiny"
breathe_projects = {}
breathe_implementation_filename_extensions = ['.c', '.cc', '.cpp']

templates_path = []
exclude_patterns = []

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'sphinx_rtd_theme'
html_title = project
html_show_sourcelink = False
html_last_updated_fmt = None
html_theme_options = {'navigation_depth': 3}
myst_heading_anchors = 0
nitpicky = True
