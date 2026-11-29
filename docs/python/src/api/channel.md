# Channel
The `channel` module defines the `channel` wrapper class, which represents a single, independent Wiener process for stochastic systems.
Multiple agents can be affected by the same `channel`, and each agent can be affected by multiple `channel`s.
The number of noise channels driving an agent's stochastic contribution is called its <b>noise dimension</b> (see [vertex.noise_dimension][ndxl.vertex.vertex.noise_dimension] and [edge.noise_dimension][ndxl.edge.edge.noise_dimension]).
An agent's noise function returns a diffusion matrix of shape `(dimension, noise_dimension)`, where `dimension` is the number of elements in the agent's state vector (see [vertex.dimension][ndxl.vertex.vertex.dimension] and [edge.dimension][ndxl.edge.edge.dimension]).

::: ndxl.channel