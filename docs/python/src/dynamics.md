# Dynamics, Noise, and Callbacks

## Creating a Vertex
We have our host `network`, but we do not yet have anything to simulate.
The next object to create is a <b>[vertex](api/vertex.md)</b>, which can be thought of as the resident components of the system we want to simulate:

- Indidivuals in an ecological predator-prey model
- Generators and loads in a power grid
- Machines in a client-server model

Vertices are created directly on the `network` object using <b>[create_vertex](api/network.md/#ndxl.network.network.create_vertex)</b>.

```python
v1 = nwk.create_vertex()
```

Created `vertex` objects are registered with their host network, so you do not need to maintain a reference like `v1` unless you want to specifically modify/access properties of that vertex later (though you could also use <b>[nwk.vertices](api/network.md/#ndxl.network.network.vertices)</b> to get a full list of vertices currently residing in `nwk`).
`v1` is currently a very boring vertex - it has a <b>[state vector](state-vectors.md)</b> containing a single $0$, and no evolution