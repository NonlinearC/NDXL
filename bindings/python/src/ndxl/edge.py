from __future__ import annotations
from . import core

__all__ = ["edge"]

# Callbacks vvvvv

NDXLEdgeDynamics = core.ctypes.CFUNCTYPE(core.ctypes.c_int, core.NDXLEdge_p, core.ctypes.POINTER(core.ctypes.c_double), core.ctypes.POINTER(core.ctypes.c_double), core.ctypes.c_double, core.ctypes.py_object)
NDXLEdgeNoise = core.ctypes.CFUNCTYPE(core.ctypes.c_int, core.NDXLEdge_p, core.ctypes.POINTER(core.ctypes.c_double), core.ctypes.POINTER(core.ctypes.c_double), core.ctypes.c_double, core.ctypes.py_object)
NDXLEdgeCallback = core.ctypes.CFUNCTYPE(core.ctypes.c_int, core.NDXLEdge_p, core.ctypes.POINTER(core.ctypes.c_double), core.ctypes.c_double, core.ctypes.py_object)
NoneEFn = NDXLEdgeDynamics(0)
NoneENz = NDXLEdgeNoise(0)
NoneECb = NDXLEdgeCallback(0)

# ^^^^^ Callbacks | constructor and destructor vvvvv

core.ndxlCreateEdge.restype = core.NDXLEdge_p
core.ndxlCreateEdge.argtypes = [core.NDXLVertex_p, core.NDXLVertex_p, core.ctypes.POINTER(core.ctypes.c_double), core.ctypes.c_size_t, core.ctypes.c_double, core.ctypes.c_char, NDXLEdgeDynamics, NDXLEdgeNoise, core.ctypes.POINTER(core.NDXLChannel_p), core.ctypes.c_size_t, NDXLEdgeCallback, core.ctypes.c_double, core.ctypes.c_double, core.ctypes.py_object]

core.ndxlDestroyEdge.restype = core.ctypes.c_int
core.ndxlDestroyEdge.argtypes = [core.NDXLEdge_p]

# ^^^^^ Constructor and destructor | getters vvvvv

core.ndxlGetEdgeCallback.restype = NDXLEdgeCallback
core.ndxlGetEdgeCallback.argtypes = [core.NDXLEdge_p]

core.ndxlGetEdgeDelay.restype = core.ctypes.c_double
core.ndxlGetEdgeDelay.argtypes = [core.NDXLEdge_p]

core.ndxlGetEdgeDestination.restype = core.NDXLVertex_p
core.ndxlGetEdgeDestination.argtypes = [core.NDXLEdge_p]

core.ndxlGetEdgeDimension.restype = core.ctypes.c_size_t
core.ndxlGetEdgeDimension.argtypes = [core.NDXLEdge_p]

core.ndxlGetEdgeDirected.restype = core.ctypes.c_char
core.ndxlGetEdgeDirected.argtypes = [core.NDXLEdge_p]

core.ndxlGetEdgeDynamics.restype = NDXLEdgeDynamics
core.ndxlGetEdgeDynamics.argtypes = [core.NDXLEdge_p]

core.ndxlGetEdgeIndex.restype = core.ctypes.c_size_t
core.ndxlGetEdgeIndex.argtypes = [core.NDXLEdge_p]

core.ndxlGetEdgeInitialState.restype = core.ctypes.POINTER(core.ctypes.c_double)
core.ndxlGetEdgeInitialState.argtypes = [core.NDXLEdge_p]

core.ndxlGetEdgeNetwork.restype = core.NDXLNetwork_p
core.ndxlGetEdgeNetwork.argtypes = [core.NDXLEdge_p]

core.ndxlGetEdgeNoise.restype = NDXLEdgeNoise
core.ndxlGetEdgeNoise.argtypes = [core.NDXLEdge_p]

core.ndxlGetEdgeNoiseDimension.restype = core.ctypes.c_size_t
core.ndxlGetEdgeNoiseDimension.argtypes = [core.NDXLEdge_p]

core.ndxlGetEdgeParams.restype = core.ctypes.py_object
core.ndxlGetEdgeParams.argtypes = [core.NDXLEdge_p]

core.ndxlGetEdgePosition.restype = core.ctypes.c_size_t
core.ndxlGetEdgePosition.argtypes = [core.NDXLEdge_p]

core.ndxlGetEdgeRelativeState.restype = core.ctypes.POINTER(core.ctypes.c_double)
core.ndxlGetEdgeRelativeState.argtypes = [core.NDXLEdge_p]

core.ndxlGetEdgeSource.restype = core.NDXLVertex_p
core.ndxlGetEdgeSource.argtypes = [core.NDXLEdge_p]

core.ndxlGetEdgeTime.restype = core.ctypes.c_double
core.ndxlGetEdgeTime.argtypes = [core.NDXLEdge_p]

# ^^^^^ Getters | setters vvvvv

core.ndxlSetEdgeCallback.restype = core.ctypes.c_int
core.ndxlSetEdgeCallback.argtypes = [core.NDXLEdge_p, NDXLEdgeCallback]

core.ndxlSetEdgeDynamics.restype = core.ctypes.c_int
core.ndxlSetEdgeDynamics.argtypes = [core.NDXLEdge_p, NDXLEdgeDynamics]

core.ndxlSetEdgeNoise.restype = core.ctypes.c_int
core.ndxlSetEdgeNoise.argtypes = [core.NDXLEdge_p, NDXLEdgeNoise]

core.ndxlSetEdgeParams.restype = core.ctypes.c_int
core.ndxlSetEdgeParams.argtypes = [core.NDXLEdge_p, core.ctypes.py_object]

# ^^^^^ Setters | functions vvvvv

core.ndxlEdgeChannel.restype = core.NDXLChannel_p
core.ndxlEdgeChannel.argtypes = [core.NDXLEdge_p, core.ctypes.c_size_t]

core.ndxlEdgeConnectsVertex.restype = core.ctypes.c_char
core.ndxlEdgeConnectsVertex.argtypes = [core.NDXLEdge_p, core.NDXLVertex_p]

core.ndxlEdgeState.restype = core.ctypes.POINTER(core.ctypes.c_double)
core.ndxlEdgeState.argtypes = [core.NDXLEdge_p]

# ^^^^^ Functions

from .core import *

# Python wrappers vvvvv

class edge:
	"""Represents a coupling between two nodes in a graph.

	Parameters
	----------
	ptr : NDXLEdge_p
		Pointer to NDXLEdge object.
	params : list
		Python-side metadata associated with the edge.

	Attributes
	----------
	_ptr : NDXLEdge_p
		The underlying `C` NDXLEdge pointer.
	_params : list
		`Python list` containing the edge's metadata.
	_cplx : Bool
		True if the state vector is (or could be) complex-valued, False otherwise.

	See Also
	--------
	[create_edge][ndxl.network.network.create_edge] : Creating an edge in a network.
	[create_edge][ndxl.vertex.vertex.create_edge] : Creating an edge from a source vertex.

	Examples
	--------
	>>> nwk = ndxl.create_network([], [], [])
	>>> v1 = nwk.create_vertex(1., dynamics=lambda v, y, t: 1.5 * v.neighbour(v.edges[0]).state)
	>>> v2 = nwk.create_vertex(2., dynamics=lambda v, y, t: -10. * y)
	>>> v1.create_edge(v2, directed=True)
	>>> def cb(net, t, t_eval, y1_eval, y2_eval):
	>>>		t_eval.append(t)
	>>>		y1_eval.append(v1.state[0])
	>>>		y2_eval.append(v2.state[0])
	>>> nwk.simulate(4., method=ndxl.methods.radau, cb=cb)
	>>> print(f"Times = {nwk.params[0]}")
	>>> print(f"Vertex 1 states = {nwk.params[1]}")
	>>> print(f"Vertex 2 states = {nwk.params[2]}")
	"""
	def __init__(self, ptr, params=None):
		self._ptr = ptr
		self._params = params if params is not None else self.network._elist[self.index][1].value
		self._cplx = self._params[-3]

	def __del__(self):
		"""Destroys the edge wrapper without releasing the actual edge memory.

		Returns
		-------
		None

		Notes
		-----
		This method should be used for destroying a edge without affecting any of its edges, noise channels, or underlying memory associated with `self._ptr`.
		If the goal is to destroy the object and its underlying memory buffer, use `destroy()` instead.

		See Also
		--------
		[`destroy`][ndxl.edge.edge.destroy] : Destroy the memory associated with this edge.
		"""
		self._ptr = None
		self._params = None

	def __bool__(self):
		return bool(self._ptr)
		
	def __eq__(self, ed):
		if isinstance(ed, edge):
			return self._Int_ptr == ed._Int_ptr
		return False

	def __ne__(self, ed):
		if isinstance(ed, edge):
			return self._Int_ptr != ed._Int_ptr
		return False

	def __hash__(self):
		return hash(self._Int_ptr)

	def __len__(self):
		_dim = ndxlGetEdgeOrder(self._ptr)
		return (_dim // 2) if self._cplx else _dim

	def __str__(self):
		return "'<ndxl.edge object at " + f"{self._Int_ptr:#0{int(platform.architecture()[0][:-3]) // 4 + 2}X}" + " {'network': " + f"<ndxl.network object at {self.network._Int_ptr:#0{int(platform.architecture()[0][:-3]) // 4 + 2}X}>" + ", 'vertex 1': " + str(self.first_vertex) + ", 'vertex 2': " + str(self.second_vertex) + ", 'state': " + str(self.state) + ", 'initial-state': " + str(self.initial_state) + ", 'time': " + str(ndxlGetEdgeTime(self._ptr)) + ", 'function': " + str(self._params[0]) + ", 'noise': " + str(self._params[1]) + ", 'callback': " + str(self._params[2]) + "}>'"

	def __repr__(self):
		return f"NDXL edge\n===========\n\nNetwork: <ndxl.network object at {self.network._Int_ptr:#0{int(platform.architecture()[0][:-3]) // 4 + 2}X}>\nVertex 1: {self.first_vertex}\nVertex 2: {self.second_vertex}\nState: {self.state}\nInitial state: {self.initial_state}\nFunction: {self._params[0]}\nNoise: {self._params[1]}\nCallback: {self._params[2]}\nTime: {ndxlGetEdgeTime(self._ptr)}\n"

	@property
	def _Int_ptr(self):
		"""Gets the raw `C` pointer associated with this edge.

		Returns
		-------
		int
			Integer representation of the underlying `C` NDXLEdge pointer wrapped by this edge.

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
		LP_NDXLEdge
			The NDXLEdge pointer managed by this edge.
		"""
		return self._ptr

	def destroy(self):
		"""Destroys the edge and its wrapped NDXLEdge pointer.

		Returns
		-------
		int
			NDXL_OK if the edge is successfully destroyed, or NDXL_ERR on failure.

		Notes
		-----
		This method should be used for destroying a edge, as it calls the underlying `C` destructor and frees up the alloacted memory.
		If the goal is to release the handle on the memory rather than outright destroy it, use `__del__` instead.
		
		Noise channels affecting this edge are not affected, though the edge is removed from their arrays of affected edges.

		See Also
		--------
		[`__del__`][ndxl.edge.edge.__del__] : Destroy the `Python` wrapper without affecting the underlying memory allocations.
		"""
		self.network._Deregister_edge(self.index)
		_res = ndxlDestroyEdge(self._ptr)
		return _res

	@property
	def callback(self):
		"""Gets the `Python` callback function currently associated with this edge.

		Returns
		-------
		callable
			The `Python` callable called by this edge after a successful integration step.
		"""
		return self._params[2]

	@callback.setter
	def callback(self, cb):
		"""Sets the `Python` callback function currently associated with this edge.

		Parameters
		----------
		cb : None or callable
			If not `None`, must have the signature `cb(ed, y, t, *args)`.

		Returns
		-------
		None
		"""
		self._params[2] = cb
		return ndxlSetEdgeCallback(self._ptr, NoneECb if cb is None else _ecb_bridge)

	@property
	def channels(self):
		"""Gets a list of all the noise channels driving this edge's diffusion matrix.

		Returns
		-------
		list
			1D-list containing all the noise channels affecting the edge.

		Notes
		-----
		The returned list can be safely iterated over, its elements modified and/or destroyed, without affecting the list indexing.
		"""
		from. channel import channel
		_nc = ndxlGetEdgeNoiseDimension(self._ptr)
		return [channel(ndxlEdgeChannel(self._ptr, i)) for i in range(_nc)]

	@property
	def cplx(self):
		"""Gets the complex-valued flag of this edge.

		Returns
		-------
		Bool
			`True` if the state-vector of the edge is complex-valued, or the `cplx` flag was set to `True` during creation, and `False` otherwise.

		See Also
		--------
		[create_edge][ndxl.network.network.create_edge] : Create an edge with complex-valued state vector in a network.

		[create_edge][ndxl.vertex.vertex.create_edge] : Create an edge with complex-valued state vector from a source vertex.
		"""
		return self._cplx

	@property
	def delay(self):
		"""Gets the delay of this edge.

		Returns
		-------
		float
			The time taken for information to travel between the vertices connected by the edge.

		Notes
		-----
		If this edge is directed, this is only the time taken for information to travel from the source to destination vertex, as information does not flow in the other direction.
		If undirected, this is the time taken for information to travel from either vertex to the other.

		See Also
		--------
		[directed][ndxl.edge.edge.directed] : Get the directionality of the edge.
		"""
		return ndxlGetEdgeDelay(self._ptr)

	@property
	def dest(self):
		"""Typing alias for `self.destination`.
		"""
		return self.destination

	@property
	def destination(self):
		"""Gets the destination vertex of this edge.

		Returns
		-------
		vertex
			The destination vertex of this edge. If the edge is directed, this is the only vertex "receiving information".

		See Also
		--------
		[source][ndxl.edge.edge.source] : Get the source vertex of the edge.
		"""
		return self.network._vlist[ndxlGetVertexIndex(ndxlGetEdgeDestination(self._ptr))][0]

	@property
	def dimension(self):
		"""Gets the dimensionality of this edge's state vector.

		Returns
		-------
		int
			The number of elements in the state vector of the edge.

		Notes
		-----
		If the state vector is complex valued (`self.cplx == True`), the dimension will return twice the number of elements assigned, as the state vector contains two parts per element: real and imaginary.
		To get the actual shape of the state vector as it was assigned, use `shape`.

		See Also
		--------
		[shape][ndxl.edge.edge.shape] : Get the shape of the state vector, accounting for complex values.
		"""
		return ndxlGetEdgeDimension(self._ptr)

	@property
	def directed(self):
		"""Gets the directionality of this edge.

		Returns
		-------
		Bool
			`True` if the edge is directed, otherwise `False`.

		See Also
		--------
		[create_edge][ndxl.network.network.create_edge] : Create a directed edge in a network.

		[create_edge][ndxl.vertex.vertex.create_edge] : Create a directed edge on a vertex.
		"""
		return True if ndxlGetEdgeDirected(self._ptr) == 1 else False

	@property
	def dynamics(self):
		"""Gets the `Python` dynamics function currently associated with this edge.

		Returns
		-------
		callable
			The `Python` callable called by this edge during integration to advance its state vector.
		"""
		return self._params[0]

	@dynamics.setter
	def dynamics(self, fn):
		"""Sets the `Python` dynamics function currently associated with this edge.

		Parameters
		----------
		fn : None or callable
			If not `None`, must have the signature `dynamics(ed, y, t, *args)`, and return a scalar or iterable with the same shape as `self.state`.

		Returns
		-------
		None
		"""
		self._params[0] = fn
		return ndxlSetEdgeDynamics(self._ptr, NoneEFn if fn is None else _efunc_bridge)

	@property
	def index(self):
		"""Gets the unique id (absolute index) of this edge.

		Returns
		-------
		int
			The "how manieth" edge created over its host network's lifetime.

		Notes
		-----
		Not to be confused with `self.position`, which gets the position (relative index) of the edge in its host network's edges array.

		See Also
		--------
		[position][ndxl.edge.edge.position] : Get the position of the edge.
		"""
		return ndxlGetEdgeIndex(self._ptr)

	@property
	def initial_state(self):
		"""Gets the initial state vector of this edge assigned at creation.

		Returns
		-------
		NumPy.ndarray
			NumPy array containing the initial state vector, with shape equal to `self.shape`.
		"""
		_dim = self.dimension
		_state = np.ctypeslib.as_array(ndxlGetEdgeInitialState(self._ptr), shape=(_dim,)).copy()
		if self._cplx:
			return _state.view(complex).reshape(self._params[-2])
		return _state.reshape(self._params[-2])

	@property
	def network(self):
		"""Gets the host network wherein this edge resides.

		Returns
		-------
		network
			The network that owns this edge.
		"""
		from .network import network as nwk
		return nwk._nwklist[ndxlGetNetworkIndex(ndxlGetEdgeNetwork(self._ptr))][0]

	@property
	def noise(self):
		"""Gets the `Python` noise function currently associated with this edge.

		Returns
		-------
		callable
			The `Python` callable called by this edge during integration to obtain its diffusion matrix.
		"""
		return self._params[1]

	@noise.setter
	def noise(self, zeta):
		"""Sets the `Python` noise function currently associated with this edge.

		Parameters
		----------
		zeta : None or callable
			If not `None`, must have the signature `noise(ed, y, t, *args)`, and return a scalar or iterable with shape `self.dimension x self.noise_dimension`.

		Returns
		-------
		None
		"""
		self._params[1] = zeta
		return ndxlSetEdgeNoise(self._ptr, NoneEFn if zeta is None else _enoise_bridge)

	@property
	def noise_dimension(self):
		"""Gets the number of noise channels affecting this edge.

		Returns
		-------
		int
			The number of columns in the diffusion matrix of this edge's noise function.

		Notes
		-----
		If the state vector is complex valued (`self.cplx == True`), the diffusion matrix is assumed to be complex valued as well.
		The return value therefore follows the same rules as `self.dimension`; to get the actual number of channels in a complex-valued edge, divide this result by two.

		See Also
		--------
		[dimension][ndxl.edge.edge.dimension] : Get the shape of the state vector.
		"""
		return ndxlGetEdgeNoiseDimension(self._ptr)
	
	@property
	def params(self):
		"""Gets the extra parameters used by this edge.

		Returns
		-------
		tuple
			Parameters tuple assigned to this edge during creation.

		See Also
		--------
		[`create_edge`][ndxl.network.network.create_edge] : Create an edge in a network.

		[`create_edge`][ndxl.vertex.vertex.create_edge] : Create an edge from a source vertex.
		"""
		return self._params[-1]

	@property
	def position(self):
		"""Gets the position (relative index) of this edge.

		Returns
		-------
		int
			The position of this edge in its host network's edges array.

		Notes
		-----
		Not to be confused with `self.index`, which gets the id (absolute index) of the edge.

		See Also
		--------
		[index][ndxl.edge.edge.index] : Get the id of the edge.
		"""
		return ndxlGetEdgeIndex(self._ptr)

	@property
	def relative_state(self):
		"""Gets the state vector of this edge as seen by either one of its connected vertices, when the edge delay is factored in.

		Returns
		-------
		NumPy.ndarray
			An array containing the state vector of this edge as seen by either of its vertices when factoring in the edge delay:
			- If `ed` is a delay edge (`ed.delay != 0`), returns a zero-vector with shape equal to `self.shape` if `t < ed.delay`, otherwise returns the current Runge-Kutta stage of the edge.
			- If `ed` is not a delay edge (`ed.delay == 0`), returns the current Runge-Kutta stage of the edge.

		Notes
		-----
		This function is commonly used in conjunction with `vert.neighbour_state(ed)` to compute delayed coupling terms in delay differential equation (DDE) dynamics.

		See Also
		--------
		[neighbour_state][ndxl.vertex.vertex.neighbour_state] : Get the state vector of a vertex relative to its neighbouring vertex along an edge after accounting for delays and directionality.
		"""
		_dim = self.dimension
		_state = np.ctypeslib.as_array(ndxlGetEdgeRelativeState(self._ptr), shape=(_dim,)).copy()
		if self._cplx:
			return _state.view(complex).reshape(self._params[-2])
		return _state.reshape(self._params[-2])

	@property
	def shape(self):
		"""Gets the shape of this edge's state vector.

		Returns
		-------
		tuple
			The number of elements in each dimension of the edge's state vector.

		Notes
		-----
		If the state vector is complex valued (`self.cplx == True`), the shape will return the number of elements assigned after combining each real and imaginary component into one object.
		To get the dimensionality of the state vector (how many elements it truly has in memory), use `dimension`.

		See Also
		--------
		[dimension][ndxl.edge.edge.dimension] : Get the number of elements in the state vector, accounting for complex values.
		"""
		return self._params[-2]

	@property
	def source(self):
		"""Gets the source vertex of this edge.

		Returns
		-------
		vertex
			The source vertex of this edge. If the edge is directed, this is the only vertex "sending information".

		See Also
		--------
		[destination][ndxl.edge.edge.destination] : Get the destination vertex of the edge.
		"""
		return self.network._vlist[ndxlGetVertexIndex(ndxlGetEdgeSource(self._ptr))][0]

	@property
	def src(self):
		"""Typing alias for `self.source`.
		"""
		return self.source

	@property
	def state(self):
		"""Provides direct access to the current state vector of this edge.

		Returns
		-------
		NumPy.ndarray
			NumPy array containing the current state vector, with shape equal to `self.shape`.

		Notes
		-----
		The returned vector points directly to the current Runge-Kutta stage of the edge, allowing in-place modifications thereof to be made.
		However, it is generally advised to not modify the state this way during integration, as this can affect the numerical properties of the integration method.
		Modification should be done before/after integration steps e.g., during a callback function.
		"""
		_dim = self.dimension
		_state = np.ctypeslib.as_array(ndxlEdgeState(self._ptr), shape=(_dim,))
		if self._cplx:
			return _state.view(complex).reshape(self._params[-2])
		return _state.reshape(self._params[-2])

	@property
	def time(self):
		"""Gets the local simulation time of this edge.

		Returns
		-------
		float
			The current simulation time of this edge, defined as the time after the most recently accepted simulation step.

		Notes
		-----
		This time is initialised to zero when the edge is created. It only updates on successful simulation steps, and does not update during step evaluations, unlike the state vector.

		See Also
		--------
		[state][ndxl.edge.edge.state] : Get the current Runge-Kutta stage of the edge.
		"""
		return ndxlGetEdgeTime(self._ptr)

	@property
	def vertices(self):
		"""Gets both vertices connected to this edge as a single iterable.

		Returns
		-------
		tuple
			Two-element tuple where the first element is the source vertex, and the second element the destination vertex, of this edge.

		See Also
		--------
		[source][ndxl.edge.edge.source] : Get the source vertex of the edge.

		[destination][ndxl.edge.edge.destination] : Get the destination vertex of the edge.
		"""
		return (self.source, self.destination)

	def channel(self, idx):
		"""Gets the channel connected to this edge by a specific relative index.

		Parameters
		----------
		idx : int
			The relative index of the channel to look for in the edge's channel array.

		Returns
		-------
		channel
			The channel whose relative index is `idx`, or `None` if `idx` is greater than or equal to the number of channels connected to the edge.

		See Also
		--------
		[`channel.index`][ndxl.channel.channel.index] : Get the absolute index of a channel.
		[`channel.position`][ndxl.channel.channel.position] : Get the relative index of a channel.
		"""
		_cnl = ndxlEdgexChannel(self._ptr, idx)
		if _cnl:
			return self.network._clist[ndxlGetChannelIndex(_cnl)][0]
		return None

	def connects_vertex(self, vert):
		"""Gets a bitmask describing the coupling of this edge to a vertex.

		Parameters
		----------
		vert : vertex
			The vertex to determine the coupling to this edge with.

		Returns
		-------
		int
			Bitmask representing the connection between this vertex and `vert`:
			- 0, if no coupling exists.
			- 1 (bit 0), if this edge is connected to `vert`.
			- 3 (bits 0 and 1), if this edge is directed and `vert` is the source vertex.
			- 5 (bits 0 and 2), if this edge is directed and `vert` is the destination vertex.
			- 7 (bits 0, 1, and 2), if this edge is a self-loop.

		Notes
		-----
		If you simply want to establish whether a connection exists without knowing the details, it is sufficient to simply compare this value to zero (no connection).
		"""
		return ndxlEdgeConnectsVertex(self._ptr, vert.c_ptr)

@NDXLEdgeDynamics
def _edyn_bridge(ed, dstate, state, time, args):
	from .network import network as nwk
	_e = nwk._nwklist[ndxlGetNetworkIndex(args)][0]._elist[ndxlGetEdgeIndex(ed)][0]
	try:
		_dim = _e.dimension
		_inview = np.ctypeslib.as_array(state, shape=(_dim,))
		_outview = np.ctypeslib.as_array(dstate, shape=(_dim,))
		if _e.cplx:
			_len = len(_e)
			_feval = _e.dynamics(_e, _inview.view(complex).reshape(_e.shape), time, *_e.params)
			_result = np.full(_len, _feval, dtype=complex) if np.isscalar(_feval) else np.asarray(_feval, dtype=complex).flatten()
			_outview[:] = _result.view(float)
		else:
			_feval = _e.dynamics(_e, _inview.reshape(_e.shape), time, *_e.params)
			_outview[:] = np.repeat(_feval, _dim) if np.isscalar(_feval) else np.asarray(_feval).flatten()
		return 0
	except BaseException as err:
		_e.network._Set_error(err)
		return -1

@NDXLEdgeNoise
def _enoise_bridge(ed, dstate, state, time, args):
	from .network import network as nwk
	_e = nwk._nwklist[ndxlGetNetworkIndex(args)][0]._elist[ndxlGetEdgeIndex(ed)][0]
	try:
		_dim = _e.dimension
		_m = _e.noise_dimension
		_inview = np.ctypeslib.as_array(state, shape=(_dim,))
		_outview = np.ctypeslib.as_array(dstate, shape=(_dim * _m,))
		if _e.cplx:
			_len = len(_e)
			_feval = _e.noise(_e, _inview.view(complex).reshape(_e.shape), time, *_e.params)
			_result = np.full(_len * _m, _feval, dtype=complex) if np.isscalar(_feval) else np.asarray(_feval, dtype=complex).flatten()
			_outview[:] = _result.view(float)
		else:
			_feval = _e.noise(_e, _inview.reshape(_e.shape), time, *_e.params)
			_outview[:] = np.repeat(_feval, _dim * _m) if np.isscalar(_feval) else np.asarray(_feval).flatten()
		return 0
	except BaseException as err:
		_e.network._Set_error(err)
		return -1

@NDXLEdgeCallback
def _ecb_bridge(ed, state, time, args):
	from .network import network as nwk
	_e = nwk._nwklist[ndxlGetNetworkIndex(args)][0]._elist[ndxlGetEdgeIndex(ed)][0]
	try:
		_dim = _e.dimension
		_view = np.ctypeslib.as_array(state, shape=(_dim,))
		if _e.cplx:
			_len = len(_e)
			_tview = _view.view(complex).reshape(_e.shape)
			_e.callback(_e, _tview, time, *_e.params)
		else:
			_e.callback(_e, _view.reshape(_e.shape), time, *_e.params)
		return 0
	except BaseException as err:
		_e.network._Set_error(err)
		return -1

# ^^^^^ Python wrappers