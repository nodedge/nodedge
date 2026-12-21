************
Introduction
************

Welcome to the Nodedge User's Manual. This manual contains information
on how to use the Nodedge software and includes the documentation for all
the modules of the package and examples illustrating their use.

..
    Overview
    ========

    Some differences from Simulink
    ==============================

Installation
============

This independent fork uses Python 3.11 and PDM 2.29.8 for development.
Install the prerequisites using the `PDM workflow guide
<https://github.com/ludodo23/nodedge/blob/main/docs/development/pdm.md>`_,
then run::

  git clone https://github.com/ludodo23/nodedge.git
  cd nodedge
  pdm use -f 3.11
  pdm lock --check
  pdm sync -G test -G dev
  pdm run start

The upstream PyPI package and installers are not releases of this fork.

Getting started
===============

.. There are two different ways to use the package. For the default interface,

To use nodedge simply import the package as follows::

    >>> import nodedge


