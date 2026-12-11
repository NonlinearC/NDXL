from __future__ import annotations
from . import core

__all__ = ["methods", "network", "create_network"]

# Callbacks vvvvv

NDXLNetworkCallback = core.ctypes.CFUNCTYPE(core.ctypes.c_int, core.NDXLNetwork_p, core.ctypes.c_double, core.ctypes.py_object)
NoneNCb = NDXLNetworkCallback(0)

# ^^^^^ Callbacks | constructor and destructor vvvvv

core.ndxlCreateNetwork.restype = core.NDXLNetwork_p
core.ndxlCreateNetwork.argtypes = [core.ctypes.py_object]

core.ndxlDestroyNetwork.restype = core.ctypes.c_int
core.ndxlDestroyNetwork.argtypes = [core.NDXLNetwork_p]

# ^^^^^ Constructor and destructor | getters vvvvv

core.ndxlGetNetworkIndex.restype = core.ctypes.c_size_t
core.ndxlGetNetworkIndex.argtypes = [core.NDXLNetwork_p]

core.ndxlGetNetworkNoiseDimension.restype = core.ctypes.c_size_t
core.ndxlGetNetworkNoiseDimension.argtypes = [core.NDXLNetwork_p]

core.ndxlGetNetworkOrder.restype = core.ctypes.c_size_t
core.ndxlGetNetworkOrder.argtypes = [core.NDXLNetwork_p]

core.ndxlGetNetworkParams.restype = core.ctypes.py_object
core.ndxlGetNetworkParams.argtypes = [core.NDXLNetwork_p]

core.ndxlGetNetworkPosition.restype = core.ctypes.c_size_t
core.ndxlGetNetworkPosition.argtypes = [core.NDXLNetwork_p]

core.ndxlGetNetworkSize.restype = core.ctypes.c_size_t
core.ndxlGetNetworkSize.argtypes = [core.NDXLNetwork_p]

core.ndxlGetNetworkTime.restype = core.ctypes.c_double
core.ndxlGetNetworkTime.argtypes = [core.NDXLNetwork_p]

# ^^^^^ Getters | setters vvvvv

core.ndxlSetNetworkParams.restype = core.ctypes.c_int
core.ndxlSetNetworkParams.argtypes = [core.NDXLNetwork_p, core.ctypes.py_object]

# ^^^^^ Setters | functions vvvvv

core.ndxlNetworkChannel.restype = core.NDXLChannel_p
core.ndxlNetworkChannel.argtypes = [core.NDXLNetwork_p, core.ctypes.c_size_t]

core.ndxlNetworkChannelByIndex.restype = core.NDXLChannel_p
core.ndxlNetworkChannelByIndex.argtypes = [core.NDXLNetwork_p, core.ctypes.c_size_t]

core.ndxlNetworkEdge.restype = core.NDXLEdge_p
core.ndxlNetworkEdge.argtypes = [core.NDXLNetwork_p, core.ctypes.c_size_t]

core.ndxlNetworkEdgeByIndex.restype = core.NDXLEdge_p
core.ndxlNetworkEdgeByIndex.argtypes = [core.NDXLNetwork_p, core.ctypes.c_size_t]

core.ndxlNetworkVertex.restype = core.NDXLVertex_p
core.ndxlNetworkVertex.argtypes = [core.NDXLNetwork_p, core.ctypes.c_size_t]

core.lib.ndxlNetworkVertexByIndex.restype = core.NDXLVertex_p
core.lib.ndxlNetworkVertexByIndex.argtypes = [core.NDXLNetwork_p, core.ctypes.c_size_t]

# ^^^^^ Functions | simulation vvvvv

core.ndxlNetworkSimulateRalston.restype = core.ctypes.c_int
core.ndxlNetworkSimulateRalston.argtypes = [core.NDXLNetwork_p, core.ctypes.c_double, core.ctypes.c_double, NDXLNetworkCallback]

core.ndxlNetworkSimulateNystrom.restype = core.ctypes.c_int
core.ndxlNetworkSimulateNystrom.argtypes = [core.NDXLNetwork_p, core.ctypes.c_double, core.ctypes.c_double, NDXLNetworkCallback]

core.ndxlNetworkSimulateDopri.restype = core.ctypes.c_int
core.ndxlNetworkSimulateDopri.argtypes = [core.NDXLNetwork_p, core.ctypes.c_double, core.ctypes.c_double, core.ctypes.c_double, core.ctypes.POINTER(core.ctypes.c_double), core.ctypes.c_size_t, NDXLNetworkCallback]

core.ndxlNetworkSimulateRkck.restype = core.ctypes.c_int
core.ndxlNetworkSimulateRkck.argtypes = [core.NDXLNetwork_p, core.ctypes.c_double, core.ctypes.c_double, core.ctypes.c_double, core.ctypes.POINTER(core.ctypes.c_double), core.ctypes.c_size_t, NDXLNetworkCallback]

core.ndxlNetworkSimulateEuler.restype = core.ctypes.c_int
core.ndxlNetworkSimulateEuler.argtypes = [core.NDXLNetwork_p, core.ctypes.c_double, core.ctypes.c_double, NDXLNetworkCallback]

core.ndxlNetworkSimulateHeun.restype = core.ctypes.c_int
core.ndxlNetworkSimulateHeun.argtypes = [core.NDXLNetwork_p, core.ctypes.c_double, core.ctypes.c_double, core.ctypes.c_double, core.ctypes.POINTER(core.ctypes.c_double), core.ctypes.c_size_t, NDXLNetworkCallback]

core.ndxlNetworkSimulateRadau.restype = core.ctypes.c_int
core.ndxlNetworkSimulateRadau.argtypes = [core.NDXLNetwork_p, core.ctypes.c_double, core.ctypes.c_double, core.ctypes.c_double, core.ctypes.POINTER(core.ctypes.c_double), core.ctypes.c_size_t, NDXLNetworkCallback]

# ^^^^^ Simulation

from .core import *

#Python wrappers vvvvv

class simulationmethod:
	def __init__(self, func, static, kwdef):
		self._func = func
		self._static = static
		self._kwdef = kwdef

	@property
	def func(self):
		return self._func

	@property
	def kwdef(self):
		return self._kwdef

	@property
	def static(self):
		return self._static

class methodnames(type):
	@property
	def ralston(self):
		return simulationmethod(core.ndxlNetworkSimulateRalston, True, (0.1,))

	@property
	def nystrom(self):
		return simulationmethod(core.ndxlNetworkSimulateNystrom, True, (0.1,))

	@property
	def dopri(self):
		return simulationmethod(core.ndxlNetworkSimulateDopri, False, (1e-6, 1e-3))

	@property
	def dormandprince(self):
		return simulationmethod(core.ndxlNetworkSimulateDopri, False, (1e-6, 1e-3))

	@property
	def rkck(self):
		return simulationmethod(core.ndxlNetworkSimulateRkck, False, (1e-7, 1e-6))

	@property
	def cashkarp(self):
		return simulationmethod(core.ndxlNetworkSimulateRkck, False, (1e-7, 1e-6))

	@property
	def euler(self):
		return simulationmethod(core.ndxlNetworkSimulateEuler, True, (0.05,))

	@property
	def maruyama(self):
		return simulationmethod(core.ndxlNetworkSimulateEuler, True, (0.05,))

	@property
	def heun(self):
		return simulationmethod(core.ndxlNetworkSimulateHeun, False, (1e-3, 1e-3))

	@property
	def radau(self):
		return simulationmethod(core.ndxlNetworkSimulateRadau, False, (1e-8, 1e-6))

	def _Get_method_by_name(self, name):
		if re.match(r"(?i)ralston", name):
			return self.ralston
		if re.match(r"(?i)nystrom", name):
			return self.nystrom
		if re.match(r"(?i)(dopri)|(dormand(-| )?prince)", name):
			return self.dopri
		if re.match(r"(?i)(rkck)|(cash(-| )?karp)", name):
			return self.rkck
		if re.match(r"(?i)euler((-| )?maruyama)?", name):
			return self.euler
		if re.match(r"(?i)heun((-| )?euler)?", name):
			return self.heun
		if re.match(r"(?i)radau( (ii)|2a)?", name):
			return self.radau
		return None

class methods(metaclass=methodnames):
	pass

class network:
	"""The core object in NDXL: a network is a host object representing a graph where vertices, edges, and noise channels can be added, and also provides the network simulation interface.

	Parameters
	----------
	ptr : NDXLNetwork_p
		Pointer to NDXLNetwork object.
	params : list
		Python-side metadata associated with the network.

	Attributes
	----------
	_ptr : NDXLNetwork_p
		The underlying `C` NDXLNetwork pointer.
	_params : list
		`Python list` containing the network's metadata.
	_vdict : dict
		Hashmap containing all vertices currently residing within the network.
	_edict : dict
		Hashmap containing all edges currently residing within the network.
	_cdict : dict
		Hashmap containing all noise channels currently residing within the network.

	See Also
	--------
	[create_network][ndxl.network.create_network] : Creating a network.

	Examples
	--------
	>>> nwk = ndxl.create_network([], [])
	>>> v = nwk.create_vertex(1., dynamics=lambda v, y, t: 2. * y * t)
	>>> def cb(net, t, t_eval, y_eval):
	>>>		t_eval.append(t)
	>>>		y_eval.append(v.state[0])
	>>> nwk.simulate(4., cb=cb)
	>>> print(f"Times = {nwk.params[0]}")
	>>> print(f"States = {nwk.params[1]}")
	"""
	_nwklist = []

	def __init__(self, ptr, params=None):
		self._ptr = ptr
		if params is not None:
			network._nwklist.append((self, ctypes.py_object(params)))
			self._params = params
		else:
			self._params = network._nwklist[self.index][1].value
		self._vlist = self._params[1]
		self._elist = self._params[2]
		self._clist = self._params[3]

	def __del__(self):
		"""Destroys the network wrapper without releasing the actual network memory.

		Returns
		-------
		None

		Notes
		-----
		This method should be used for destroying a network without affecting any of its associated vertices, edges, noise channels, or underlying memory associated with `self._ptr`.
		If the goal is to destroy the objects and their underlying memory buffers, use `destroy()` instead.

		See Also
		--------
		[`destroy`][ndxl.network.network.destroy] : Destroy the memory associated with this network, as well as all of its vertices, edges, and noise channels.
		"""
		self._ptr = None
		self._params = None
		self._vlist = None
		self._elist = None
		self._clist = None

	def __bool__(self):
		return bool(self._ptr)
		
	def __eq__(self, nwk):
		if isinstance(nwk, network):
			return self._Int_ptr == nwk._Int_ptr
		return False

	def __ne__(self, nwk):
		if isinstance(nwk, network):
			return self._Int_ptr != nwk._Int_ptr
		return False

	def __hash__(self):
		return hash(self._Int_ptr)

	def __str__(self):
		return "'<ndxl.network object at " + f"{id(self._Int_ptr):#0{int(platform.architecture()[0][:-3]) // 4 + 2}X}" + " {'order': " + str(ndxlGetNetworkOrder(self._ptr)) + ", 'size': " + str(ndxlGetNetworkSize(self._ptr)) + ", 'time': " + str(ndxlGetNetworkTime(self._ptr)) + "}>'"

	def __repr__(self):
		return f"NDXL network\n============\n\nVertices (order): {ndxlGetNetworkOrder(self._Int_ptr)}\nEdges (size): {ndxlGetNetworkSize(self._ptr)}\nTime: {ndxlGetNetworkTime(self._ptr)}\n"

	def _Deregister_channel(self, idx):
		"""Deregisters a noise channel from this network.

		Parameters
		----------
		idx : int
			Index of the NDXLChannel pointer to be removed.

		Returns
		-------
		None

		Notes
		-----
		This function is for internal use only, and should not be called by the user!
		"""
		self._clist[idx] = None

	def _Deregister_edge(self, idx):
		"""Deregisters an edge from this network.

		Parameters
		----------
		idx : int
			Index of the NDXLEdge pointer to be removed.

		Returns
		-------
		None

		Notes
		-----
		This function is for internal use only, and should not be called by the user!
		"""
		self._elist[idx] = None

	def _Deregister_vertex(self, idx):
		"""Deregisters a vertex from this network.

		Parameters
		----------
		idx : int
			Index of the NDXLVertex pointer to be removed.

		Returns
		-------
		None

		Notes
		-----
		This function is for internal use only, and should not be called by the user!
		"""
		self._vlist[idx] = None

	def _Set_error(self, err):
		"""Sets the internal error state of this network.

		Parameters
		----------
		err : BaseException
			The exception that should next be raised.

		Returns
		-------
		None

		Notes
		-----
		This function is for internal use only, and should not be called by the user!
		"""
		self._params[-2] = err

	@property
	def _Sim_cb(self):
		"""Gets this network's callback currently used for simulation.

		Returns
		-------
		callable
			The Python callable called after each successful integration step.

		Notes
		-----
		This function is for internal use only, and should not be called by the user!
		"""
		return self._params[0]

	@property
	def _Int_ptr(self)->int:
		"""Gets the raw `C` pointer associated with this network.

		Returns
		-------
		int
			Integer representation of the underlying `C` NDXLNetwork pointer wrapped by this network.

		Notes
		-----
		This function is for internal use only, and should not be called by the user!
		"""
		return ctypes.cast(self._ptr, ctypes.c_void_p).value

	@property
	def c_ptr(self)->LP_NDXLNetwork:
		"""Gets the ctypes object pointing to the underlying C memory.

		Returns
		-------
		LP_NDXLNetwork
			The NDXLNetwork pointer managed by this network.
		"""
		return self._ptr

	def destroy(self)->int:
		"""Destroys the network and its wrapped NDXLNetwork pointer.

		Returns
		-------
		int
			NDXL_OK if the network is successfully destroyed, or NDXL_ERR on failure.

		Notes
		-----
		This method should be used for destroying a network and all its associated vertices, edges, and noise channels, as it calls the underlying `C` destructor and frees up the alloacted memory.
		If the goal is to release the handle on the memory rather than outright destroy it, use `__del__` instead.

		See Also
		--------
		[`__del__`][ndxl.network.network.__del__] : Destroy the `Python` wrapper without affecting the underlying memory allocations.
		"""
		network._nwklist[self.index] = None
		_res = ndxlDestroyNetwork(self._ptr)
		return _res

	@property
	def channels(self):
		"""Gets a list of all the noise channels in this network.

		Returns
		-------
		list
			1D-list containing all the noise channels in the network.

		Notes
		-----
		The returned list can be safely iterated over, its elements modified and/or destroyed, without affecting the list indexing.
		"""
		return [_c[0] for _c in self._clist if _c is not None]

	@property
	def edges(self):
		"""Gets a list of all the edges in this network.

		Returns
		-------
		list
			1D-list containing all the edges in the network.

		Notes
		-----
		The returned list can be safely iterated over, its elements modified and/or destroyed, without affecting the list indexing.
		"""
		return [_e[0] for _e in self._elist if _e is not None]

	@property
	def index(self):
		"""Gets the unique id (absolute index) of this network.

		Returns
		-------
		int
			The "how manieth" network created over the program's lifetime.

		Notes
		-----
		Not to be confused with `self.position`, which gets the position (relative index) of the network in the global networks array.

		See Also
		--------
		[position][ndxl.network.network.position] : Get the position of the network.
		"""
		return ndxlGetNetworkIndex(self._ptr)

	@property
	def noise_dimension(self):
		"""Gets the number of noise channels in this network.

		Returns
		-------
		int
			The number of noise channels, used and unused, in the network.
		"""
		return ndxlGetNetworkOrder(self._ptr)

	@property
	def order(self):
		"""Gets the number of vertices in this network.

		Returns
		-------
		int
			The number of vertices, dynamic and static, in the network.
		"""
		return ndxlGetNetworkOrder(self._ptr)
	
	@property
	def params(self):
		"""Gets the extra parameters used by this network.

		Returns
		-------
		tuple
			Parameters tuple assigned to this network during creation.

		See Also
		--------
		[`create_network`][ndxl.network.create_network] : Create a network.
		"""
		return self._params[-1]

	@property
	def position(self):
		"""Gets the position (relative index) of this network.

		Returns
		-------
		int
			The position of this network in its the global networks array.

		Notes
		-----
		Not to be confused with `self.index`, which gets the id (absolute index) of the network.

		See Also
		--------
		[index][ndxl.network.network.index] : Get the id of the network.
		"""
		return ndxlGetNetworkIndex(self._ptr)

	@property
	def size(self):
		"""Gets the number of edges in this network.

		Returns
		-------
		int
			The number of edges, directed, undirected, dynamic, and static, in the network.
		"""
		return ndxlGetNetworkSize(self._ptr)

	@property
	def time(self):
		"""Gets the local simulation time of this network.

		Returns
		-------
		float
			The current simulation time of this network, defined as the time after the most recently accepted simulation step.

		Notes
		-----
		This time is initialised to zero when the network is created. It only updates on successful simulation steps, and does not update during step evaluations.
		"""
		return ndxlGetNetworkTime(self._ptr)

	@property
	def vertices(self):
		"""Gets a list of all the vertices in this network.

		Returns
		-------
		list
			1D-list containing all the vertices in the network.

		Notes
		-----
		The returned list can be safely iterated over, its elements modified and/or destroyed, without affecting the list indexing.
		"""
		return [_v[0] for _v in self._vlist if _v is not None]

	def create_channel(self, args=None):
		"""Creates a new noise channel on this network, representing an independent Wiener process that can affect vertices and edges via a noise function.

		Parameters
		----------
		args : None or scalar or iterable, optional
			Extra parameters used by this channel, converted into a tuple before use. Default is `None`.
		"""
		from .channel import channel
		_args = () if args is None else ((args,) if np.isscalar(args) else copy.deepcopy(args))
		_cparams = [_args]
		_channel = channel(ndxlCreateChannel(self._ptr, self._ptr), _cparams)
		self._clist.append((_channel, ctypes.py_object(_cparams)))
		return _channel

	def create_vertex(self, state=None, dynamics=None, noise=None, channels=None, cb=None, atol=0., rtol=0., args=None, cplx=False):
		"""Creates a new vertex in this network.

		Parameters
		----------
		state : None or scalar or iterable, optional
			Initial conditions of this vertex, converted to a NumPy.ndarray before use. Default is `None`, which assigns an initial value of `0` to the vertex.
		dynamics : None or callable, optional
			How the state vector of the agent evolves over time, subject to the initial conditions defined by `state`. If provided, must have the signature `dynamics(vert, x, t, *args)`, and return a scalar or iterable with the same shape as `state`. Default is `None`, meaning the state vector does not evolve over time (static vertex).
		noise : None or callable, optional
			Stochastic process driving the state vector of the vertex. If provided, must have the signature `noise(vert, x, t, *args)`, and return a scalar or iterable with shape `(len(state), len(channels))` corresponding to the local diffusion matrix. Default is `None`, meaning the state vector evolution is purely deterministic.
		channels: None or channel or iterable of channel, optional
			Noise channels driving the stochastic process defined by `noise`. If both `channels` and `noise` are `None`, then a new, independent channel assigned only to this vertex is created. If provided as an iterable, `None` elements are allowed, where each `None` entry also creates to a new, independent channel assigned to only this vertex. Default is `None`.
		cb : None or callable, optional
			If provided, must have the signature `cb(vert, x, t, *args)`, which is called once after each successful time step during simulation. Note that unlike network callbacks passed to `simulate()`, this callback is NOT called at `t=0`.
		atol : float
			Absolute tolerance (no. correct decimal places) used during simulation. If `0`, the absolute tolerance passed to the `simulate()` function is used. Default is `0`.
		rtol : float
			Relative tolerance (no. correct digits) used during simulation. If `0`, the relative tolerance passed to the `simulate()` function is used. Default is `0`.
		args : None or scalar or iterable, optional
			Extra parameters used by this vertex, converted to a tuple before use. Default is `None`.
		cplx : Bool, optional
			Whether the state vector of this vertex is (or ever will be) complex-valued. If `state` contains complex values, this argument is forced to `True`. If `state` does not contain complex values but the dynamics or noise of this vertex might result in complex values, set this to `True`. Default is `False`.

		Returns
		-------
		vertex
			A new vertex if creation thereof is successful, or `None` otherwise.
		"""
		from .vertex import vertex, _vdyn_bridge, _vnoise_bridge, _vcb_bridge, NoneVFn, NoneVNz, NoneVCb
		_state0 = 0. if state is None else state
		_nstate = 1
		_sstate = ()
		_cplx = cplx
		_args = () if args is None else ((args,) if np.isscalar(args) else copy.deepcopy(args))
		_arr = np.array([_state0]) if np.isscalar(_state0) else np.asarray(_state0)
		_sstate = _arr.shape
		if np.issubdtype(_arr.dtype, np.complexfloating) or cplx:
			_st = _arr.flatten().astype(complex)
			_nstate = len(_st) * 2
			_state = np.ctypeslib.as_ctypes(_st.view(float))
			_cplx = True
		else:
			_st = _arr.flatten().astype(float)
			_nstate = len(_st)
			_state = np.ctypeslib.as_ctypes(_st)
		if channels is None:
			if noise is None:
				_nchannels = 0
				_cn = None
			else:
				_nchannels = 0 if _state is None else len(_state)
				_carr = [None for _ in range(_nchannels)]
				_cn = (NDXLChannel_p * _nchannels)(*_carr)
		else:
			_carr = np.array([channels]) if np.isscalar(channels) else np.asarray(channels).flatten()
			_carr = [(None if _x is None else _x.c_ptr) for _x in _carr]
			_nchannels = len(_carr)
			_cn = (NDXLChannel_p * _nchannels)(*_carr)
		_vparams = [dynamics, noise, cb, _cplx, _sstate, _args]
		_vert = vertex(ndxlCreateVertex(self._ptr, _state, _nstate, NoneVFn if dynamics is None else _vdyn_bridge, NoneVNz if noise is None else _vnoise_bridge, _cn, _nchannels, NoneVCb if cb is None else _vcb_bridge, atol, rtol, self._ptr), _vparams)
		self._vlist.append((_vert, ctypes.py_object(_vparams)))
		return _vert

	def create_edge(self, src, dest, state=None, delay=0., directed=False, dynamics=None, noise=None, channels=None, cb=None, atol=0., rtol=0., args=None, cplx=False):
		"""Creates a new edge between two vertices in this network.

		Parameters
		----------
		src : vertex or NDXLVertex_p
			The source vertex.
		dest : vertex or NDXLVertex_p
			The destination vertex. Must be part of the same network as `src` i.e., `src.network == dest.network`. If `src` and `dest` are the same vertex, creates a self-loop.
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
		Edges can also be created directly on the source vertex using `src.create_edge(dest, ...)`.

		See Also
		--------
		[vertex.network][ndxl.vertex.vertex.network] : Get the owning network of a vertex.

		[vertex.create_edge][ndxl.vertex.vertex.create_edge] : Create an edge from the source vertex.
		"""
		from .edge import edge, _edyn_bridge, _enoise_bridge, _ecb_bridge, NoneEFn, NoneENz, NoneECb
		_state0 = 0. if state is None else state
		_state = None
		_nstate = 1
		_sstate = ()
		_cplx = cplx
		_args = () if args is None else ((args,) if np.isscalar(args) else copy.deepcopy(args))
		_arr = np.array([_state0]) if np.isscalar(_state0) else np.asarray(_state0)
		_sstate = _arr.shape
		if np.issubdtype(_arr.dtype, np.complexfloating) or cplx:
			_st = _arr.flatten().astype(complex)
			_nstate = len(_st) * 2
			_state = np.ctypeslib.as_ctypes(_st.view(float))
			_cplx = True
		else:
			_st = _arr.flatten().astype(float)
			_nstate = len(_st)
			_state = np.ctypeslib.as_ctypes(_st)
		if channels is None:
			if noise is None:
				_nchannels = 0
				_cn = None
			else:
				_nchannels = 0 if _state is None else len(_state)
				_carr = [None for _ in range(_nchannels)]
				_cn = (NDXLChannel_p * _nchannels)(*_carr)
		else:
			_carr = np.array([channels]) if np.isscalar(channels) else np.asarray(channels).flatten()
			_carr = [(None if _x is None else _x.c_ptr) for _x in _carr]
			_nchannels = len(_carr)
			_cn = (NDXLChannel_p * _nchannels)(*_carr)
		_eparams = [dynamics, noise, cb, _cplx, _sstate, _args]
		_edge = edge(ndxlCreateEdge(src if isinstance(src, NDXLVertex_p) else src.c_ptr, dest if isinstance(dest, NDXLVertex_p) else dest.c_ptr, _state, _nstate, delay, 1 if directed else 0, NoneEFn if dynamics is None else _edyn_bridge, NoneENz if noise is None else _enoise_bridge, _cn, _nchannels, NoneECb if cb is None else _ecb_bridge, atol, rtol, self._ptr), _eparams)
		self._elist.append((_edge, ctypes.py_object(_eparams)))
		return _edge

	def simulate(self, tspan, method=None, **simkwargs):
		"""Simulates a network over a given time span using a specified numerical method.

		Parameters
		----------
		tspan : float
			Duration of the simulation, starting at `self.time` (which is zero if no simulations have been run yet). Must be greater than zero.
		method : str or simulationmethod, optional
			Which numerical method to use. Default is 'dopri' (ndxl.methods.dopri).
		**simkwargs : dict, optional
			Method-specific arguments passed to the underlying solver; see 'Other Parameters'.

		Other Parameters
		----------------
		h, step, stepsize, step_size : None or float
			Fixed step-size used by static stepping algorithms like 'ralston' (ndxl.methods.ralston). If `None`, uses the default of `0.1` for deterministic methods, and `0.05` for for stochastic methods.
		atol, abstol : None or float
			Absolute tolerance (no. correct decimal places) used by adaptive algorithms like 'dopri' (ndxl.methods.dopri). If `None`, uses the default of `1e-6` for explicit methods, `1e-8` for implicit methods, and `1e-3` for stochastic methods.
		rtol, reltol : None or float
			Relative tolerance (no. correct digits) used by adaptive algorithms. If `None`, uses the default of `1e-3` for explicit methods, `1e-6` for implicit methods, and `1e-3` for stochastic methods.
		tstops, t_stops, timestops, time_stops : None or float or iterable of float
			Time points adaptive algorithms must evaluate, in addition to that which is automatically determined by the solver. Must be sorted and lie within `[self.time, self.time + tspan]`. Default is `None`.
		cb, callback : None or callable
			If provided, must have the signature `cb(net, t, *args)`, which is called once at `t=0`, then again after each successful time step. Repeated simulations on the same network do not perform the initial call again. Default is `None`.

		Returns
		-------
		int
			NDXL_OK if the simulation completed successfully, or NDXL_ERR if the simulation failed prematurely.

		Raises
		------
		TypeError
			If any of the parameters are not of the correct type (or of a type convertible to the required type).
		ValueError
			If an unkown method name is provided, or the simulation fails due to an external error.
		KeyError
			If an unknown or repeated keyword is passed to `**simkwargs`.

		Examples
		--------
		>>> # Simulate `nwk` object using default integrator
		>>> nwk.simulate(5.)
		>>>
		>>> # Simulate `nwk` by specifying a method
		>>> nwk.simulate(5., method="dopri")
		>>> nwk.simulate(5., method=ndxl.methods.dopri)
		>>>
		>>> # Some methods have multiple aliases
		>>> nwk.simulate(5., method=ndxl.methods.rkck)
		>>> nwk.simulate(5., method="rkck")
		>>> nwk.simulate(5., method=ndxl.methods.cashkarp)
		>>> nwk.simulate(5., method="cash karp")
		>>>
		>>> # **simkwargs for static methods
		>>> nwk.simulate(5., method="ralston", h=0.05, cb=lambda n, t: print(f"Time = {t}"))
		>>> nwk.simulate(5., method=ndxl.methods.nystrom, h=1e-3)
		>>>
		>>> # **simkwargs for adaptive methods
		>>> nwk.simulate(5., method="radau", atol=1e-5 rtol=1e-7)
		>>> nwk.simulate(5., method=ndxl.methods.heun, tstops=[1., 3.])
		>>> nwk.simulate(5., cb=lambda n, t: print(f"Time = {t}"))
		"""
		# Ensure tspan is a numeric, non-complex value
		if (not isinstance(tspan, float)) and (not isinstance(tspan, int)):
			raise TypeError(f"Expected numeric value for tspan, got {tspan} of type {type(tspan)}.")

		# Use DOPRI method by default, ensure passed method is one of the NDXL options
		if method is None:
			_method = methods.dopri
		elif isinstance(method, simulationmethod):
			_method = method
		elif isinstance(method, str):
			_method = methods._Get_method_by_name(method.strip().lower())
			if _method is None:
				raise ValueError(f"Unknown method name '{method}'.")
		else:
			raise TypeError(f"Expected simulation method or string for method, got {method} of type {type(method)}.")

		# Extract simkwargs based on whether method is static or adaptive, ensure passed parameters are of correct type
		if _method.static:
			_step = simkwargs.pop("h", simkwargs.pop("step", simkwargs.pop("stepsize", simkwargs.pop("step_size", _method.kwdef[0]))))
			if (not isinstance(_step, float)) and (not isinstance(_step, int)):
				raise TypeError(f"Expected numeric value for step size, got {_span} of type {type(_span)}.")
		else:
			_atol = simkwargs.pop("atol", simkwargs.pop("abstol", _method.kwdef[0]))
			if (not isinstance(_atol, float)) and (not isinstance(_atol, int)):
				raise TypeError(f"Expected numeric value for absolute tolerance, got {_atol} of type {type(_atol)}.")
			_rtol = simkwargs.pop("rtol", simkwargs.pop("reltol", _method.kwdef[1]))
			if (not isinstance(_rtol, float)) and (not isinstance(_rtol, int)):
				raise TypeError(f"Expected numeric value for relative tolerance, got {_rtol} of type {type(_rtol)}.")
			_tstops = simkwargs.pop("tstops", simkwargs.pop("t_stops", simkwargs.pop("timestops", simkwargs.pop("time_stops", None))))
			if _tstops is None:
				_nstops = 0
			else:
				_stops = [_tstops] if np.isscalar(_tstops) else list(_tstops)
				for i, _stop in enumerate(_stops):
					if (not isinstance(_stop, float)) and (not isinstance(_stop, int)):
						raise TypeError(f"Expected numeric values for time stops, got {_stop} of type {type(_stop)} at index {i}.")
					_stops[i] = float(_stop)
				_nstops = len(_stops)
				_tstops = (ctypes.c_double * _nstops)(*_stops)

		# Validate callback
		_cb = simkwargs.pop("cb", simkwargs.pop("callback", None))
		if _cb is not None:
			if not inspect.isfunction(_cb):
				raise TypeError(f"Expected function for callback, got {_cb} of type {type(_cb)}.")
			_sig = inspect.signature(_cb)
			if not _sig.bind(self, 0., *self._params[-1]):
				raise TypeError(f"Callback must have signature cb(nwk, t, *args).")

		# Ensure no remaining keywords after extraction
		if len(simkwargs) > 0:
			raise KeyError(f"Got unexpected or unsupported keyword argument '{next(iter(simkwargs))}'.")

		# Run simulation
		self._params[0] = _cb
		if _method.static:
			_result = _method.func(self._ptr, tspan, _step, NoneNCb if _cb is None else _ncb_bridge)
		else:
			_result = _method.func(self._ptr, tspan, _atol, _rtol, _tstops, _nstops, NoneNCb if _cb is None else _ncb_bridge)
		if self._params[-2] is not None:
			_err = self._params[-2]
			self._params[-2] = None
			try:
				raise _err
			except BaseException as _simerr:
				traceback.print_exc()
		if _result != NDXL_OK:
			print_error()
			try:
				raise ValueError(f"Simulation exited with code {get_last_error_code()}: {get_last_error_msg()}")
			except ValueError as _simerr:
				traceback.print_exc()
		self._params[0] = None
		return _result

	def channel(self, idx):
		"""Gets the channel in this network by a specific relative index.

		Parameters
		----------
		idx : int
			The relative index of the channel to look for.

		Returns
		-------
		channel
			The channel whose relative index is `idx`, or `None` if `idx` is greater than or equal to the number of channels in the network.

		See Also
		--------
		[`channel_by_index`][ndxl.network.network.channel_by_index] : Get the channel whose index (order of creation) is specified.
		[`channel.index`][ndxl.channel.channel.index] : Get the absolute index of a channel.
		[`channel.position`][ndxl.channel.channel.position] : Get the relative index of a channel.
		"""
		if idx < len(self._clist):
			return self._clist[idx][0]
		return None

	def channel_by_index(self, idx):
		"""Gets the channel in this network with a specific absolute index.

		Parameters
		----------
		idx : int
			The absolute index of the channel to look for.

		Returns
		-------
		channel
			The channel whose absolute index is `idx`, or `None` if no such channel exists.

		See Also
		--------
		[`channel`][ndxl.network.network.channel] : Get the channel at a specific position in the network's channel array.
		[`channel.index`][ndxl.channel.channel.index] : Get the absolute index of a channel.
		[`channel.position`][ndxl.channel.channel.position] : Get the relative index of a channel.
		"""
		for _cnl in self._clist:
			if _cnl[0].index == idx:
				return _cnl[0]
		return None

	def edge(self, idx):
		"""Gets the edge in this network by a specific relative index.

		Parameters
		----------
		idx : int
			The relative index of the edge to look for.

		Returns
		-------
		edge
			The edge whose relative index is `idx`, or `None` if `idx` is greater than or equal to the number of edges in the network.

		See Also
		--------
		[`edge_by_index`][ndxl.network.network.edge_by_index] : Get the edge whose index (order of creation) is specified.
		[`edge.index`][ndxl.edge.edge.index] : Get the absolute index of a edge.
		[`edge.position`][ndxl.edge.edge.position] : Get the relative index of a edge.
		"""
		if idx < len(self._elist):
			return self._elist[idx][0]
		return None

	def edge_by_index(self, idx):
		"""Gets the edge in this network with a specific absolute index.

		Parameters
		----------
		idx : int
			The absolute index of the edge to look for.

		Returns
		-------
		edge
			The edge whose absolute index is `idx`, or `None` if no such edge exists.

		See Also
		--------
		[`edge`][ndxl.network.network.edge] : Get the edge at a specific position in the network's edge array.
		[`edge.index`][ndxl.edge.edge.index] : Get the absolute index of a edge.
		[`edge.position`][ndxl.edge.edge.position] : Get the relative index of a edge.
		"""
		for _ed in self._elist:
			if _ed[0].index == idx:
				return _ed[0]
		return None

	def vertex(self, idx):
		"""Gets the vertex in this network by a specific relative index.

		Parameters
		----------
		idx : int
			The relative index of the vertex to look for.

		Returns
		-------
		vertex
			The vertex whose relative index is `idx`, or `None` if `idx` is greater than or equal to the number of vertices in the network.

		See Also
		--------
		[`vertex_by_index`][ndxl.network.network.vertex_by_index] : Get the vertex whose index (order of creation) is specified.
		[`vertex.index`][ndxl.vertex.vertex.index] : Get the absolute index of a vertex.
		[`vertex.position`][ndxl.vertex.vertex.position] : Get the relative index of a vertex.
		"""
		if idx < len(self._vlist):
			return self._vlist[idx][0]
		return None

	def vertex_by_index(self, idx):
		"""Gets the vertex in this network with a specific absolute index.

		Parameters
		----------
		idx : int
			The absolute index of the vertex to look for.

		Returns
		-------
		vertex
			The vertex whose absolute index is `idx`, or `None` if no such vertex exists.

		See Also
		--------
		[`vertex`][ndxl.network.network.vertex] : Get the vertex at a specific position in the network's vertex array.
		[`vertex.index`][ndxl.vertex.vertex.index] : Get the absolute index of a vertex.
		[`vertex.position`][ndxl.vertex.vertex.position] : Get the relative index of a vertex.
		"""
		for _vert in self._vlist:
			if _vert[0].index == idx:
				return _vert[0]
		return None

def create_network(*args):
	"""Creates an empty network (no vertices, edges, or noise channels).

	Parameters
	----------
	*args : tuple
		Extra information used by the network.

	Returns
	-------
	network
		A new, empty network.
	"""
	_args = tuple([arg for arg in args])
	_nparams = [None, [], [], [], None, _args]
	return network(ndxlCreateNetwork(None), _nparams)

@NDXLNetworkCallback
def _ncb_bridge(nwk, time, args):
	_n = network._nwklist[ndxlGetNetworkIndex(nwk)][0]
	try:
		_n._Sim_cb(_n, time, *_n.params)
		return 0
	except BaseException as err:
		_n._Set_error(err)
		return -1

# ^^^^^ Python wrappers