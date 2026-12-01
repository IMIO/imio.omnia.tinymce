"""Installer for the imio.omnia.tinymce package."""

from setuptools import setup

long_description = "\n\n".join(
    [
        open("README.rst").read(),
        open("CONTRIBUTORS.rst").read(),
        open("CHANGES.rst").read(),
    ]
)


setup(
    name="imio.omnia.tinymce",
    version="2.1.dev0",
    description="TinyMCE plugin integrating iMio's Omnia AI API for Plone",
    long_description=long_description,
    # Get more from https://pypi.org/classifiers/
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Environment :: Web Environment",
        "Framework :: Plone",
        "Framework :: Plone :: Addon",
        "Framework :: Plone :: 6.2",
        "Programming Language :: Python",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Programming Language :: Python :: 3.14",
        "Operating System :: OS Independent",
    ],
    keywords="Python Plone CMS TinyMCE AI Omnia",
    author="Antoine Duchêne",
    author_email="antoine.duchene@imio.be",
    url="https://github.com/IMIO/imio.omnia.tinymce",
    project_urls={
        "Source": "https://github.com/IMIO/imio.omnia.tinymce",
        "Tracker": "https://github.com/IMIO/imio.omnia.tinymce/issues",
    },
    license_expression="GPL-2.0-only",
    include_package_data=True,
    zip_safe=False,
    python_requires=">=3.12",
    install_requires=[
        # -*- Extra requirements: -*-
        "z3c.jbot",
        "plone.api>=1.8.4",
        "imio.omnia.core>=2.0",
        "collective.z3cform.datagridfield",
        "plone.app.layout",
        "plone.app.registry",
        "plone.autoform",
        "plone.protect",
        "plone.registry",
        "plone.z3cform",
        "Products.CMFPlone",
        "Products.GenericSetup",
        "Zope",
    ],
    extras_require={
        "test": [
            "plone.app.testing",
            "plone.testing>=5.0.0",
            "plone.app.robotframework[debug]",
            "plone.browserlayer",
            "robotsuite",
        ],
    },
    entry_points="""
    [z3c.autoinclude.plugin]
    target = plone
    [console_scripts]
    update_locale = imio.omnia.tinymce.locales.update:update_locale
    """,
)
