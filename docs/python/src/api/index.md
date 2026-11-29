# API Reference
The `NDXL Python` API provides a high-level interface to the underlying `NDXL` simulation library.
It exposes the functionality of the `C` library through `Python` wrapper objects and functions, allowing users to construct, configure, and simulate complex networks without directly interacting with the underlying `C` interface.

The `Python` API is organised into several modules, each responsible for a particular component of the library.

## Module structure
| Module | Description | Page |
|---|---|---|
| `ndxl.core` | Core definitions, constants, and low-level bindings to the `NDXL C` library. | [Core](core.md) |
| `ndxl.network` | Network construction, simulation, and integration methods. | [Network](network.md) |
| `ndxl.vertex` | Vertex construction, state access, and vertex-specific functionality. | [Vertex](vertex.md) |
| `ndxl.edge` | Edge construction, coupling, and edge-specific functionality. | [Edge](edge.md) |
| `ndxl.channel` | Noise channel construction and management. | [Channel](channel.md) |

The `network`, `vertex`, `edge`, and `channel` objects represent the primary components of an `NDXL` simulation. Networks contain vertices and edges, while noise channels can be associated with the vertices and edges they affect.

## `Python` interface conventions
The `Python` interface uses familiar `Python` objects and conventions wherever possible. In particular:

- Network components are represented by `Python` classes.
- State vectors and other numerical data are exposed through NumPy arrays.
- User-defined dynamics, noise, and callback functions are supplied as `Python` callables.
- Simulation methods are selected through the `ndxl.methods` interface.
- Additional user-defined parameters can be supplied when constructing network components.

Some objects expose direct access to underlying simulation state. The behaviour and lifetime of such data are documented alongside the corresponding properties and methods.

## API reference
The following pages document the individual modules and their available classes, functions, and attributes.

- [Core](core.md)
- [Network](network.md)
- [Vertex](vertex.md)
- [Edge](edge.md)
- [Channel](channel.md)