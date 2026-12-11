from __future__ import annotations
from . import core

__all__ = ["vertex"]

# Callbacks vvvvv

NDXLVertexDynamics = core.ctypes.CFUNCTYPE(core.ctypes.c_int, core.NDXLVertex_p, core.ctypes.POINTER(core.ctypes.c_double), core.ctypes.POINTER(core.ctypes.c_double), core.ctypes.c_double, core.ctypes.py_object)
NDXLVertexNoise = core.ctypes.CFUNCTYPE(core.ctypes.c_int, core.NDXLVertex_p, core.ctypes.POINTER(core.ctypes.c_double), core.ctypes.POINTER(core.ctypes.c_double), core.ctypes.c_double, core.ctypes.py_object)
NDXLVertexCallback = core.ctypes.CFUNCTYPE(core.ctypes.c_int, core.NDXLVertex_p, core.ctypes.POINTER(core.ctypes.c_double), core.ctypes.c_double, core.ctypes.py_object)
NoneVFn = NDXLVertexDynamics(0)
NoneVNz = NDXLVertexNoise(0)
NoneVCb = NDXLVertexCallback(0)

# ^^^^^ Callbacks | constructor and destructor vvvvv

core.ndxlCreateVertex.restype = core.NDXLVertex_p
core.ndxlCreateVertex.argtypes = [core.NDXLNetwork_p, core.ctypes.POINTER(core.ctypes.c_double), core.ctypes.c_size_t, NDXLVertexDynamics, NDXLVertexNoise, core.ctypes.POINTER(core.NDXLChannel_p), core.ctypes.c_size_t, NDXLVertexCallback, core.ctypes.c_double, core.ctypes.c_double, core.ctypes.py_object]

core.ndxlDestroyVertex.restype = core.ctypes.c_int
core.ndxlDestroyVertex.argtypes = [core.NDXLVertex_p]

# ^^^^^ Constructor and destructor | getters vvvvv

core.ndxlGetVertexCallback.restype = NDXLVertexCallback
core.ndxlGetVertexCallback.argtypes = [core.NDXLVertex_p]

core.ndxlGetVertexDegree.restype = core.ctypes.c_size_t
core.ndxlGetVertexDegree.argtypes = [core.NDXLVertex_p]

core.ndxlGetVertexDegreeIn.restype = core.ctypes.c_size_t
core.ndxlGetVertexDegreeIn.argtypes = [core.NDXLVertex_p]

core.ndxlGetVertexDegreeOut.restype = core.ctypes.c_size_t
core.ndxlGetVertexDegreeOut.argtypes = [core.NDXLVertex_p]

core.ndxlGetVertexDimension.restype = core.ctypes.c_size_t
core.ndxlGetVertexDimension.argtypes = [core.NDXLVertex_p]

core.ndxlGetVertexDynamics.restype = NDXLVertexDynamics
core.ndxlGetVertexDynamics.argtypes = [core.NDXLVertex_p]

core.ndxlGetVertexIndex.restype = core.ctypes.c_size_t
core.ndxlGetVertexIndex.argtypes = [core.NDXLVertex_p]

core.ndxlGetVertexInitialState.restype = core.ctypes.POINTER(core.ctypes.c_double)
core.ndxlGetVertexInitialState.argtypes = [core.NDXLVertex_p]

core.ndxlGetVertexNeighbour.restype = core.NDXLVertex_p
core.ndxlGetVertexNeighbour.argtypes = [core.NDXLVertex_p, core.NDXLEdge_p]

core.ndxlGetVertexNeighbourDimension.restype = core.ctypes.c_size_t
core.ndxlGetVertexNeighbourDimension.argtypes = [core.NDXLVertex_p, core.NDXLEdge_p]

core.ndxlGetVertexNeighbourState.restype = core.ctypes.POINTER(core.ctypes.c_double)
core.ndxlGetVertexNeighbourState.argtypes = [core.NDXLVertex_p, core.NDXLEdge_p]

core.ndxlGetVertexNetwork.restype = core.NDXLNetwork_p
core.ndxlGetVertexNetwork.argtypes = [core.NDXLVertex_p]

core.ndxlGetVertexNoise.restype = NDXLVertexNoise
core.ndxlGetVertexNoise.argtypes = [core.NDXLVertex_p]

core.ndxlGetVertexNoiseDimension.restype = core.ctypes.c_size_t
core.ndxlGetVertexNoiseDimension.argtypes = [core.NDXLVertex_p]

core.ndxlGetVertexParams.restype = core.ctypes.py_object
core.ndxlGetVertexParams.argtypes = [core.NDXLVertex_p]

core.ndxlGetVertexPosition.restype = core.ctypes.c_size_t
core.ndxlGetVertexPosition.argtypes = [core.NDXLVertex_p]

core.ndxlGetVertexTime.restype = core.ctypes.c_double
core.ndxlGetVertexTime.argtypes = [core.NDXLVertex_p]

# ^^^^^ Getters | setters vvvvv

core.ndxlSetVertexCallback.restype = core.ctypes.c_int
core.ndxlSetVertexCallback.argtypes = [core.NDXLVertex_p, NDXLVertexCallback]

core.ndxlSetVertexDynamics.restype = core.ctypes.c_int
core.ndxlSetVertexDynamics.argtypes = [core.NDXLVertex_p, NDXLVertexDynamics]

core.ndxlSetVertexNoise.restype = core.ctypes.c_int
core.ndxlSetVertexNoise.argtypes = [core.NDXLVertex_p, NDXLVertexNoise]

core.ndxlSetVertexParams.restype = core.ctypes.c_int
core.ndxlSetVertexParams.argtypes = [core.NDXLVertex_p, core.ctypes.py_object]

# ^^^^^ Setters | functions vvvvv

core.ndxlVertexChannel.restype = core.NDXLChannel_p
core.ndxlVertexChannel.argtypes = [core.NDXLVertex_p, core.ctypes.c_size_t]

core.ndxlVertexEdge.restype = core.NDXLEdge_p
core.ndxlVertexEdge.argtypes = [core.NDXLVertex_p, core.ctypes.c_size_t]

core.ndxlVertexHasNeighbour.restype = core.ctypes.c_char
core.ndxlVertexHasNeighbour.argtypes = [core.NDXLVertex_p, core.NDXLVertex_p]

core.ndxlVertexState.restype = core.ctypes.POINTER(core.ctypes.c_double)
core.ndxlVertexState.argtypes = [core.NDXLVertex_p]

# ^^^^^ Functions

from .core import *

# Python wrappers vvvvv

class vertex:
	"""Represents a node in a graph.

	Parameters
	----------
	ptr : NDXLVertex_p
		Pointer to NDXLVertex object.
	params : list
		Python-side metadata associated with the vertex.

	Attributes
	----------
	_ptr : NDXLVertex_p
		The underlying `C` NDXLVertex pointer.
	_params : list
		`Python list` containing the vertex's metadata.
	_cplx : Bool
		True if the state vector is (or could be) complex-valued, False otherwise.

	See Also
	--------
	[create_vertex][ndxl.network.network.create_vertex] : Creating a vertex.

	Examples
	--------
	>>> nwk = ndxl.create_network([], [])
	>>> v = nwk.create_vertex(1., dynamics=lambda v, y, t: t)
	>>> def cb(net, t, t_eval, y_eval):
	>>>		t_eval.append(t)
	>>>		y_eval.append(v.state[0])
	>>> nwk.simulate(4., method=ndxl.methods.cashkarp, cb=cb)
	>>> print(f"Times = {nwk.params[0]}")
	>>> print(f"States = {nwk.params[1]}")
	"""
	def __init__(self, ptr, params=None):
		self._ptr = ptr
		self._params = params if params is not None else self.network._vlist[self.index][1].value
		self._cplx = self._params[-3]

	def __del__(self):
		"""Destroys the vertex wrapper without releasing the actual vertex memory.

		Returns
		-------
		None

		Notes
		-----
		This method should be used for destroying a vertex without affecting any of its edges, noise channels, or underlying memory associated with `self._ptr`.
		If the goal is to destroy the object and its underlying memory buffer, use `destroy()` instead.

		See Also
		--------
		[`destroy`][ndxl.vertex.vertex.destroy] : Destroy the memory associated with this vertex.
		"""
		self._ptr = None
		self._params = None

	def __bool__(self):
		return bool(self._ptr)
	
	def __eq__(self, vert):
		if isinstance(vert, vertex):
			return self._Int_ptr == vert._Int_ptr
		return False

	def __ne__(self, vert):
		if isinstance(vert, vertex):
			return self._Int_ptr != vert._Int_ptr
		return False

	def __hash__(self):
		return hash(self._Int_ptr)

	def __len__(self):
		_dim = ndxlGetVertexOrder(self._ptr)
		return (_dim // 2) if self._cplx else _dim

	def __str__(self):
		return f"'<ndxl.vertex object at " + f"{self._Int_ptr:#0{int(platform.architecture()[0][:-3]) // 4 + 2}X}" + " {'network': " + f"<ndxl.network object at {self.network._Int_ptr:#0{int(platform.architecture()[0][:-3]) // 4 + 2}X}>" + ", 'degree': " + str(ndxlGetVertexDegree(self._ptr)) + ", 'in-degree': " + str(ndxlGetVertexDegreeIn(self._ptr)) + ", 'out-degree': " + str(ndxlGetVertexDegreeOut(self._ptr)) + ", 'state': " + str(self.state) + ", 'initial-state': " + str(self.initial_state) + ", 'time': " + str(ndxlGetVertexTime(self._ptr)) + ", 'function': " + str(self._params[0]) + ", 'noise': " + str(self._params[1]) + ", 'callback': " + str(self._params[2]) + "}>'"

	def __repr__(self):
		return f"NDXL vertex\n===========\n\nNetwork: <ndxl.network object at {self.network._Int_ptr:#0{int(platform.architecture()[0][:-3]) // 4 + 2}X}>\nState: {self.state}\nInitial state: {self.initial_state}\nDegree: {ndxlGetVertexDegree(self._ptr)}\nIn-degree: {ndxlGetVertexDegreeIn(self._ptr)}\nOut-degree: {ndxlGetVertexDegreeOut(self._ptr)}\nFunction: {self._params[0]}\nNoise: {self._params[1]}\nCallback: {self._params[2]}\nTime: {ndxlGetVertexTime(self._ptr)}\n"

	@property
	def _Int_ptr(self):
		"""Gets the raw `C` pointer associated with this vertex.

		Returns
		-------
		int
			Integer representation of the underlying `C` NDXLVertex pointer wrapped by this vertex.

		Notes
		-----
		This function is for internal use only, and should not be called by the user!
		"""
		return ctypes.cast(self._ptr, ctypes.c_void_p).value

	@property
	def c_ptr(self):
		"""Gets the ctypes object pointing to the underlying C memory.

		Returns
		-------
		LP_NDXLVertex
			The NDXLVertex pointer managed by this vertex.
		"""
		return self._ptr

	def destroy(self):
		"""Destroys the vertex and its wrapped NDXLVertex pointer.

		Returns
		-------
		int
			NDXL_OK if the vertex is successfully destroyed, or NDXL_ERR on failure.

		Notes
		-----
		This method should be used for destroying a vertex, as it calls the underlying `C` destructor and frees up the alloacted memory.
		If the goal is to release the handle on the memory rather than outright destroy it, use `__del__` instead.
		
		Destroying a vertex also destroys all edges connected to it, in turn invalidating any Python wrappers referencing those edges.
		
		Noise channels affecting this vertex are not affected, though the vertex is removed from their arrays of affected vertices.

		See Also
		--------
		[`__del__`][ndxl.vertex.vertex.__del__] : Destroy the `Python` wrapper without affecting the underlying memory allocations.
		"""
		for e in list(self.edges):
			e.destroy()
		self.network._Deregister_vertex(self.index)
		_res = ndxlDestroyVertex(self._ptr)
		return _res

	@property
	def callback(self):
		"""Gets the `Python` callback function currently associated with this vertex.

		Returns
		-------
		callable
			The `Python` callable called by this vertex after a successful integration step.
		"""
		return self._params[2]

	@callback.setter
	def callback(self, cb):
		"""Sets the `Python` callback function currently associated with this vertex.

		Parameters
		----------
		cb : None or callable
			If not `None`, must have the signature `cb(vert, x, t, *args)`.

		Returns
		-------
		None
		"""
		self._params[2] = cb
		return ndxlSetVertexCallback(self._ptr, NoneVCb if cb is None else _vcb_bridge)

	@property
	def channels(self):
		"""Gets a list of all the noise channels driving this vertex's diffusion matrix.

		Returns
		-------
		list
			1D-list containing all the noise channels affecting the vertex.

		Notes
		-----
		The returned list can be safely iterated over, its elements modified and/or destroyed, without affecting the list indexing.
		"""
		from .channel import channel
		_nc = ndxlGetVertexNoiseDimension(self._ptr)
		return [channel(ndxlVertexChannel(self._ptr, i)) for i in range(_nc)]

	@property
	def cplx(self):
		"""Gets the complex-valued flag of this vertex.

		Returns
		-------
		Bool
			`True` if the state-vector of the vertex is complex-valued, or the `cplx` flag was set to `True` during creation, and `False` otherwise.

		See Also
		--------
		[create_vertex][ndxl.network.network.create_vertex] : Create a vertex with complex-valued state vector.
		"""
		return self._cplx

	@property
	def degree(self):
		"""Gets the number of edges connected to this vertex.

		Returns
		-------
		int
			The number of edges, directed and undirected, connected to this vertex.

		See Also
		--------
		[degree_in][ndxl.vertex.vertex.degree_in] : Get only the number of edges flowing "into" this vertex.

		[degree_out][ndxl.vertex.vertex.degree_out] : Get only the number of edges flowing "out of" this vertex.
		"""
		return ndxlGetVertexDegree(self._ptr)

	@property
	def degree_in(self):
		"""Gets the number of edges directed into this vertex.

		Returns
		-------
		int
			The number of directed edges for whom this vertex is the `destination` vertex.

		See Also
		--------
		[degree][ndxl.vertex.vertex.degree] : Get the total number of edges connected to this vertex.

		[degree_out][ndxl.vertex.vertex.degree_out] : Get only the number of edges flowing "out of" this vertex.
		"""
		return ndxlGetVertexDegreeIn(self._ptr)

	@property
	def degree_out(self):
		"""Gets the number of edges directed out of this vertex.

		Returns
		-------
		int
			The number of directed edges for whom this vertex is the `source` vertex.

		See Also
		--------
		[degree][ndxl.vertex.vertex.degree] : Get the total number of edges connected to this vertex.

		[degree_in][ndxl.vertex.vertex.degree_in] : Get only the number of edges flowing "into" this vertex.
		"""
		return ndxlGetVertexDegreeOut(self._ptr)

	@property
	def dimension(self):
		"""Gets the dimensionality of this vertex's state vector.

		Returns
		-------
		int
			The number of elements in the state vector of the vertex.

		Notes
		-----
		If the state vector is complex valued (`self.cplx == True`), the dimension will return twice the number of elements assigned, as the state vector contains two parts per element: real and imaginary.
		To get the actual shape of the state vector as it was assigned, use `shape`.

		See Also
		--------
		[shape][ndxl.vertex.vertex.shape] : Get the shape of the state vector, accounting for complex values.
		"""
		return ndxlGetVertexDimension(self._ptr)

	@property
	def dynamics(self):
		"""Gets the `Python` dynamics function currently associated with this vertex.

		Returns
		-------
		callable
			The `Python` callable called by this vertex during integration to advance its state vector.
		"""
		return self._params[0]

	@dynamics.setter
	def dynamics(self, fn):
		"""Sets the `Python` dynamics function currently associated with this vertex.

		Parameters
		----------
		fn : None or callable
			If not `None`, must have the signature `dynamics(vert, x, t, *args)`, and return a scalar or iterable with the same shape as `self.state`.

		Returns
		-------
		None
		"""
		self._params[0] = fn
		return ndxlSetVertexDynamics(self._ptr, NoneVFn if fn is None else _vfunc_bridge)

	@property
	def edges(self):
		"""Gets a list of all the edges, directed and undirected, connected to this vertex.

		Returns
		-------
		list
			1D-list containing all the edges connected to the vertex.

		Notes
		-----
		The returned list can be safely iterated over, its elements modified and/or destroyed, without affecting the list indexing.
		"""
		from .edge import edge
		_ne = ndxlGetVertexDegree(self._ptr)
		return [edge(ndxlVertexEdge(self._ptr, i)) for i in range(_ne)]

	@property
	def index(self):
		"""Gets the unique id (absolute index) of this vertex.

		Returns
		-------
		int
			The "how manieth" vertex created over its host network's lifetime.

		Notes
		-----
		Not to be confused with `self.position`, which gets the position (relative index) of the vertex in its host network's vertices array.

		See Also
		--------
		[position][ndxl.vertex.vertex.position] : Get the position of the vertex.
		"""
		return ndxlGetVertexIndex(self._ptr)

	@property
	def initial_state(self):
		"""Gets the initial state vector of this vertex assigned at creation.

		Returns
		-------
		NumPy.ndarray
			NumPy array containing the initial state vector, with shape equal to `self.shape`.
		"""
		_dim = self.dimension
		_state = np.ctypeslib.as_array(ndxlGetVertexInitialState(self._ptr), shape=(_dim,)).copy()
		if self._cplx:
			return _state.view(complex).reshape(self._params[-2])
		return _state.reshape(self._params[-2])

	@property
	def network(self):
		"""Gets the host network wherein this vertex resides.

		Returns
		-------
		network
			The network that owns this vertex.
		"""
		from .network import network as nwk
		return nwk._nwklist[ndxlGetNetworkIndex(ndxlGetVertexNetwork(self._ptr))][0]

	@property
	def noise(self):
		"""Gets the `Python` noise function currently associated with this vertex.

		Returns
		-------
		callable
			The `Python` callable called by this vertex during integration to obtain its diffusion matrix.
		"""
		return self._params[1]

	@noise.setter
	def noise(self, zeta):
		"""Sets the `Python` noise function currently associated with this vertex.

		Parameters
		----------
		zeta : None or callable
			If not `None`, must have the signature `noise(vert, x, t, *args)`, and return a scalar or iterable with shape `self.dimension x self.noise_dimension`.

		Returns
		-------
		None
		"""
		self._params[1] = zeta
		return ndxlSetVertexNoise(self._ptr, NoneVFn if zeta is None else _vnoise_bridge)

	@property
	def noise_dimension(self):
		"""Gets the number of noise channels affecting this vertex.

		Returns
		-------
		int
			The number of columns in the diffusion matrix of this vertex's noise function.

		Notes
		-----
		If the state vector is complex valued (`self.cplx == True`), the diffusion matrix is assumed to be complex valued as well.
		The return value therefore follows the same rules as `self.dimension`; to get the actual number of channels in a complex-valued vertex, divide this result by two.

		See Also
		--------
		[dimension][ndxl.vertex.vertex.dimension] : Get the shape of the state vector.
		"""
		return ndxlGetVertexNoiseDimension(self._ptr)
	
	@property
	def params(self):
		"""Gets the extra parameters used by this vertex.

		Returns
		-------
		tuple
			Parameters tuple assigned to this vertex during creation.

		See Also
		--------
		[`create_vertex`][ndxl.network.network.create_vertex] : Create a vertex.
		"""
		return self._params[-1]

	@property
	def position(self):
		"""Gets the position (relative index) of this vertex.

		Returns
		-------
		int
			The position of this vertex in its host network's vertices array.

		Notes
		-----
		Not to be confused with `self.index`, which gets the id (absolute index) of the vertex.

		See Also
		--------
		[index][ndxl.vertex.vertex.index] : Get the id of the vertex.
		"""
		return ndxlGetVertexIndex(self._ptr)

	@property
	def shape(self):
		"""Gets the shape of this vertex's state vector.

		Returns
		-------
		tuple
			The number of elements in each dimension of the vertex's state vector.

		Notes
		-----
		If the state vector is complex valued (`self.cplx == True`), the shape will return the number of elements assigned after combining each real and imaginary component into one object.
		To get the dimensionality of the state vector (how many elements it truly has in memory), use `dimension`.

		See Also
		--------
		[dimension][ndxl.vertex.vertex.dimension] : Get the number of elements in the state vector, accounting for complex values.
		"""
		return self._params[-2]

	@property
	def state(self):
		"""Provides direct access to the current state vector of this vertex.

		Returns
		-------
		NumPy.ndarray
			NumPy array containing the current state vector, with shape equal to `self.shape`.

		Notes
		-----
		The returned vector points directly to the current Runge-Kutta stage of the vertex, allowing in-place modifications thereof to be made.
		However, it is generally advised to not modify the state this way during integration, as this can affect the numerical properties of the integration method.
		Modification should be done before/after integration steps e.g., during a callback function.
		"""
		_dim = self.dimension
		_state = np.ctypeslib.as_array(ndxlVertexState(self._ptr), shape=(_dim,))
		if self._cplx:
			return _state.view(complex).reshape(self._params[-2])
		return _state.reshape(self._params[-2])

	@property
	def time(self):
		"""Gets the local simulation time of this vertex.

		Returns
		-------
		float
			The current simulation time of this vertex, defined as the time after the most recently accepted simulation step.

		Notes
		-----
		This time is initialised to zero when the vertex is created. It only updates on successful simulation steps, and does not update during step evaluations, unlike the state vector.

		See Also
		--------
		[state][ndxl.vertex.vertex.state] : Get the current Runge-Kutta stage of the vertex.
		"""
		return ndxlGetVertexTime(self._ptr)

	def create_edge(self, vert, state=None, delay=0., directed=False, dynamics=None, noise=None, channels=None, cb=None, atol=0., rtol=0., args=None, cplx=False):
		"""Creates a new edge with this vertex as the source vertex.

		Parameters
		----------
		vert : vertex or NDXLVertex_p
			The destination vertex. Must be part of the same network as this vertex (`self.network == vert.network`). If this and `vert` are the same vertex, creates a self-loop.
		state : None or scalar or iterable, optional
			Initial conditions of this edge, converted to a NumPy.ndarray before use. Default is `None`, which assigns an initial value of `0` to the edge.
		delay : float, optional
			How long information takes to travel from `src` to `dest`. If `directed` is `False`, this is also the time taken for information to travel the opposite direction. Historical state information for `src` and `dest` is stored up to `t - delay`. Default is `0`.
		directed : Bool, optional
			If True, information only flows from `src` to `dest` (directed edge), and in both directions if `False` (undirected edge). Default is `False`.
		dynamics : None or callable, optional
			How the state vector of the agent evolves over time, subject to the initial conditions defined by `state`. If provided, must have the signature `dynamics(edge, y, t, *args)`, and return a scalar or iterable with the same shape as `state`. Default is `None`, meaning the state vector does not evolve over time (static edge).
		noise : None or callable, optional
			Stochastic process driving the state vector of the edge. If provided, must have the signature `noise(edge, y, t, *args)`, and return a scalar or iterable with shape `(len(state), len(channels))` corresponding to the local diffusion matrix. Default is `None`, meaning the state vector evolution is purely deterministic.
		channels: None or channel or iterable of channel, optional
			Noise channels driving the stochastic process defined by `noise`. If both `channels` and `noise` are `None`, then a new, independent channel assigned only to this edge is created. If provided as an iterable, `None` elements are allowed, where each `None` entry also creates to a new, independent channel assigned to only this edge. Default is `None`.
		cb : None or callable, optional
			If provided, must have the signature `cb(edge, y, t, *args)`, which is called once after each successful time step during simulation. Note that unlike network callbacks passed to `simulate()`, this callback is NOT called at `t=0`.
		atol : float
			Absolute tolerance (no. correct decimal places) used during simulation. If `0`, the absolute tolerance passed to the `simulate()` function is used. Default is `0`.
		rtol : float
			Relative tolerance (no. correct digits) used during simulation. If `0`, the relative tolerance passed to the `simulate()` function is used. Default is `0`.
		args : None or scalar or iterable, optional
			Extra parameters used by this edge, converted to a tuple before use. Default is `None`.
		cplx : Bool, optional
			Whether the state vector of this edge is (or ever will be) complex-valued. If `state` contains complex values, this argument is forced to `True`. If `state` does not contain complex values but the dynamics or noise of this edge might result in complex values, set this to `True`. Default is `False`.

		Returns
		-------
		edge
			A new edge if creation thereof is successful, or `None` otherwise.

		Notes
		-----
		Edges can also be created directly in the network using `nwk.create_edge(self, vert, ...)`.

		See Also
		--------
		[network][ndxl.vertex.vertex.network] : Get the owning network of the vertex.

		[network.create_edge][ndxl.network.network.create_edge] : Create an edge between two vertices in a network.
		"""
		return self.network.create_edge(self, vert, state, delay, directed, dynamics, noise, channels, cb, atol, rtol, args, cplx)

	def channel(self, idx):
		"""Gets the channel connected to this vertex by a specific relative index.

		Parameters
		----------
		idx : int
			The relative index of the channel to look for in the vertex's channel array.

		Returns
		-------
		channel
			The channel whose relative index is `idx`, or `None` if `idx` is greater than or equal to the number of channels connected to the vertex.

		See Also
		--------
		[`channel.index`][ndxl.channel.channel.index] : Get the absolute index of a channel.
		[`channel.position`][ndxl.channel.channel.position] : Get the relative index of a channel.
		"""
		_cnl = ndxlVertexChannel(self._ptr, idx)
		if _cnl:
			return self.network._clist[ndxlGetChannelIndex(_cnl)][0]
		return None

	def edge(self, idx):
		"""Gets the edge connected to this vertex by a specific relative index.

		Parameters
		----------
		idx : int
			The relative index of the edge to look for in the vertex's edge array.

		Returns
		-------
		edge
			The edge whose relative index is `idx`, or `None` if `idx` is greater than or equal to the number of edges connected to the vertex.

		See Also
		--------
		[`edge.index`][ndxl.edge.edge.index] : Get the absolute index of a edge.
		[`edge.position`][ndxl.edge.edge.position] : Get the relative index of a edge.
		"""
		_ed = ndxlVertexEdge(self._ptr, idx)
		if _ed:
			return self.network._elist[ndxlGetEdgeIndex(_ed)][0]
		return None

	def has_neighbour(self, vert):
		"""Gets a bitmask describing the coupling between this vertex and another.

		Parameters
		----------
		vert : vertex
			The vertex to determine the coupling to this vertex with.

		Returns
		-------
		int
			Bitmask representing the connection between this vertex and `vert`:
			- 0, if no coupling exists.
			- 1 (bit 0), if at least one undirected edge exists.
			- 3 (bits 0 and 1), if this vertex has at least one directed edge to `vert`.
			- 5 (bits 0 and 2), if `vert` has at least one directed edge to this vertex.
			- 7 (bits 0, 1, and 2), if at least one of each type of coupling exists between this vertex and `vert`.

		Notes
		-----
		If you simply want to establish whether a connection exists without knowing the details, it is sufficient to simply compare this value to zero (no connection).
		"""
		return ndxlVertexHasNeighbour(self._ptr, vert.c_ptr)

	def neighbour(self, ed):
		"""Gets the neighbouring vertex on the other end of an edge.

		Parameters
		----------
		ed : edge
			The edge to get the neighbouring vertex across from. Edge directedness is ignored.

		Returns
		-------
		vertex
			If this vertex is connected by `ed`, returns the other vertex connected by `ed`, otherwise returns `None`.
		"""
		_vert = ndxlGetVertexNeighbour(self._ptr, ed.c_ptr)
		if _vert:
			return self.network._vlist[ndxlGetVertexIndex(_vert)][0]
		return None

	def neighbour_shape(self, ed):
		"""Gets the shape of the state vector of the neighbouring vertex on the other end of an edge.

		Parameters
		----------
		ed : edge
			The edge to get the neighbouring vertex's shape across from. Edge directedness is ignored.

		Returns
		-------
		tuple
			If this vertex is connected by `ed`, returns the shape of the state vector of the other vertex connected by `ed`, otherwise returns `None`.
		"""
		_vert = ndxlGetVertexNeighbour(self._ptr, ed.c_ptr)
		if _vert:
			return self.network._vlist[ndxlGetVertexIndex(_vert)][0].shape
		return None

	def neighbour_state(self, ed):
		"""Gets the state vector of the vertex on the other end of an edge, as seen by this vertex, when edge directionality and delay are factored in.

		Parameters
		----------
		ed : edge
			The edge to get the neighbouring vertex's state vector across from. Edge directedness is not ignored.

		Returns
		-------
		NumPy.ndarray
			An array containing the state vector of the neighbouring vertex on `ed` as seen by this vertex when factoring in edge delays and directionality:
			- If `ed` is directed with this vertex as the source, returns an array of zeros with shape equal to `self.neighbour_shape(ed)`.
			- If `ed` is a delay edge (`ed.delay != 0`), returns the initial state of the neighbouring vertex (equivalent to `self.neighbour(ed).initial_state`) if `t < ed.delay`, otherwise returns the historical state of the neighbouring vertex at `t - ed.delay`.
			- If `ed` is not a delay edge (`ed.delay == 0`), returns the current Runge-Kutta stage of the neighbouring vertex (equivalent to `self.neighbour(ed).state`).
			- Otherwise, returns `None`.

		Notes
		-----
		This function is commonly used in conjunction with `ed.relative_state` to compute delayed coupling terms in delay differential equation (DDE) dynamics.

		See Also
		--------
		[neighbour_shape][ndxl.vertex.vertex.neighbour_shape] : Get the shape of a neighbouring vertex's state vector.

		[relative_state][ndxl.edge.edge.relative_state] : Get the state vector of an edge relative to a vertex after accounting for delays and directionality.
		"""
		_vert = self.neighbour(ed)
		if _vert:
			_dim = _vert.dimension
			return np.ctypeslib.as_array(ndxlGetVertexNeighbourState(self._ptr, ed.c_ptr), shape=(_dim,)).view(complex if _vert.cplx else float).reshape(_vert.shape)
		return None

@NDXLVertexDynamics
def _vdyn_bridge(vert, dstate, state, time, args):
	from .network import network as nwk
	_v = nwk._nwklist[ndxlGetNetworkIndex(args)][0]._vlist[ndxlGetVertexIndex(vert)][0]
	try:
		_dim = _v.dimension
		_inview = np.ctypeslib.as_array(state, shape=(_dim,))
		_outview = np.ctypeslib.as_array(dstate, shape=(_dim,))
		if _v.cplx:
			_len = len(_v)
			_feval = _v.dynamics(_v, _inview.view(complex).reshape(_v.shape), time, *_v.params)
			_result = np.full(_len, _feval, dtype=complex) if np.isscalar(_feval) else np.asarray(_feval, dtype=complex).flatten()
			_outview[:] = _result.view(float)
		else:
			_feval = _v.dynamics(_v, _inview.reshape(_v.shape), time, *_v.params)
			_outview[:] = np.repeat(_feval, _dim) if np.isscalar(_feval) else np.asarray(_feval).flatten()
		return 0
	except BaseException as err:
		_v.network._Set_error(err)
		return -1

@NDXLVertexNoise
def _vnoise_bridge(vert, dstate, state, time, args):
	from .network import network as nwk
	_v = nwk._nwklist[ndxlGetNetworkIndex(args)][0]._vlist[ndxlGetVertexIndex(vert)][0]
	try:
		_dim = _v.dimension
		_m = _v.noise_dimension
		_inview = np.ctypeslib.as_array(state, shape=(_dim,))
		_outview = np.ctypeslib.as_array(dstate, shape=(_dim * _m,))
		if _v.cplx:
			_len = len(_v)
			_feval = _v.noise(_v, _inview.view(complex).reshape(_v.shape), time, *_v.params)
			_result = np.full(_feval, _len * _m) if np.isscalar(_feval) else np.asarray(_feval, dtype=complex).flatten()
			_outview[:] = _result.view(float)
		else:
			_feval = _v.noise(_v, _inview.reshape(_v.shape), time, *_v.params)
			_outview[:] = np.repeat(_feval, _dim * _m) if np.isscalar(_feval) else np.asarray(_feval).flatten()
		return 0
	except BaseException as err:
		_v.network._Set_error(err)
		return -1

@NDXLVertexCallback
def _vcb_bridge(vert, state, time, args):
	from .network import network as nwk
	_v = nwk._nwklist[ndxlGetNetworkIndex(args)][0]._vlist[ndxlGetVertexIndex(vert)][0]
	try:
		_dim = _v.dimension
		_view = np.ctypeslib.as_array(state, shape=(_dim,))
		if _v.cplx:
			_len = len(_v)
			_tview = _view.view(complex).reshape(_v.shape)
			_v.callback(_v, _tview, time, *_v.params)
		else:
			_v.callback(_v, _view.reshape(_v.shape), time, *_v.params)
		return 0
	except BaseException as err:
		_v.network._Set_error(err)
		return -1

# ^^^^^ Python wrappers