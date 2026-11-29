# Network Construction
The fundamental object in `NDXL` is a <b>[`network`](api/network.md)</b>, which represents a host graph where vertices, agents, and noise channels can be added.
Networks also serve as the <b>[simulation](simulation.md)</b> target.

All `NDXL` programs begin with a `network`; multiple networks can exist simultaneously, but only one can be simulated at a time.
Networks are created using <b>[create_network](api/network.md#create_network)</b>, which takes in a variadic `*args tuple` corresponding to extra data/objects used by the network.

```python
import ndxl

# Create network with no args
nwk1 = ndxl.create_network()

# Hypothetical scenario: a two-node graph
# We would want an output list for each node's state vector
# We also want an output list for the time evaluations
nwk2 = ndxl.create_network([], [], [])

# An individual list for each vertex quickly becomes tedious and confusing
# Luckily, *args can be anything, so we'll use a dictionary for readable mapping
nwk3 = ndxl.create_network({f"v{i}": [] for i in range(1000)})
```

Under the hood, a deep copy of `*args` is made and stored by the `network` object, which has two important consequences:

- Users do not need to worry about maintaining object lifetimes; the `network` retains full ownership of its own parameters
- Objects passed to `*args` are not mutated in-place, and should be accessed using <b>[nwk.params](api/network.md/#ndxl.network.network.params)</b>

