# NDXL Documentation
Welcome to the Network Dynamics eXperimentation Library (`NDXL`) documentation {{ environment.NDXL_VERSION }}.

Looking for another release? Visit the <b>[documentation version index](https://nonlinearc.github.io/NDXL/)</b>.

If this is your first visit, we recommend treating the documentation as a book, going from basic concepts to advanced tutorials and implementation details.

## What is NDXL?
`NDXL` is a cross-platform and programming language-independent package for simulating complex network dynamics, with an emphasis on dynamic topologies.
What this simply means is:

- `NDXL` can be used on Windows, Linux, and x86-64 macOS (note that arm64 macOS is currently unsupported)
- It can be integrated into any programming language capable of interfacing with compiled `C` libraries
- It facilitates simulation of networks whose number and arrangement of vertices and edges change over time
- It supports a wide range of network structures and systems of differential equations, including ordinary, delayed, and stochastic dynamics

This documentation specifically covers the `Python` implementation of `NDXL`, the source code of which can be found on <b>[GitHub](https://github.com/NonlinearC/NDXL/tree/main/bindings/python)</b>.

You can also find the `C API` source code and its documentation in the <b>[main repository](https://github.com/NonlinearC/NDXL/tree/main/NDXL)</b>.

## Why use NDXL?
A wide variety of scientific disciplines rely on network-based modelling to simulate complex systems composed of interacting, potentially heterogeneous components.
These include, but are not limited to:

- Physics/chemistry: gas-particle ensembles, solid atomic lattices, many-body problem
- Engineering: power grids, oscillator networks, heat flow, Josephson junctions
- Biology: predator-prey communities, algal clusters, viral infection
- Sociology: follower networks, friend groups
- Information technology: client-server interactions, internet of things

These networks often exhibit behaviour which is difficult/impossible to capture in most other simulation software, for example:

- A power grid with generators and loads constantly being added/removed
- An individual-based ecological model in which organisms reproduce, die, and interact with a changing population
- A computer network with servers going up/down and clients connecting/disconnecting
- An ensemble of gas particles that slowly leak into the environment

`NDXL` makes simulating these easy, as vertices and edges can be added to/removed from/changed in the network while a simulation is running.
This process is detailed in the @ref dyntop section.

## Where to begin?
The documentation is split into seven parts, sorted according to a typical workflow in `NDXL`:

- <b>[Getting started](getting-started.md)</b>
- <b>[Network construction](network-construction.md)</b>
- <b>[State vectors](state-vectors.md)</b>
- <b>[Agent dynamics](dynamics.md)</b>
- <b>[Simulation](simulation.md)</b>
- <b>[Examples](examples.md)</b>
- <b>[API reference](api/index.md)</b>