from __future__ import annotations
from . import core

__all__ = ["channel"]

# Constructor and destructor vvvvv

core.ndxlCreateChannel.restype = core.NDXLChannel_p
core.ndxlCreateChannel.argtypes = [core.NDXLNetwork_p, core.ctypes.py_object]

core.ndxlDestroyChannel.restype = core.ctypes.c_int
core.ndxlDestroyChannel.argtypes = [core.NDXLChannel_p]

# ^^^^^ Constructor and destructor | getters vvvvv

core.ndxlGetChannelEdgeDimension.restype = core.ctypes.c_size_t
core.ndxlGetChannelEdgeDimension.argtypes = [core.NDXLChannel_p]

core.ndxlGetChannelIndex.restype = core.ctypes.c_size_t
core.ndxlGetChannelIndex.argtypes = [core.NDXLChannel_p]

core.ndxlGetChannelNetwork.restype = core.NDXLNetwork_p
core.ndxlGetChannelNetwork.argtypes = [core.NDXLChannel_p]

core.ndxlGetChannelParams.restype = core.ctypes.py_object
core.ndxlGetChannelParams.argtypes = [core.NDXLChannel_p]

core.ndxlGetChannelPosition.restype = core.ctypes.c_size_t
core.ndxlGetChannelPosition.argtypes = [core.NDXLChannel_p]

core.ndxlGetChannelVertexDimension.restype = core.ctypes.c_size_t
core.ndxlGetChannelVertexDimension.argtypes = [core.NDXLChannel_p]

# ^^^^^ Getters | setters vvvvv

core.ndxlSetChannelParams.restype = core.ctypes.c_int
core.ndxlSetChannelParams.argtypes = [core.NDXLChannel_p, core.ctypes.py_object]

# ^^^^^ Setters | functions

core.ndxlChannelEdge.restype = core.NDXLEdge_p
core.ndxlChannelEdge.argtypes = [core.NDXLChannel_p, core.ctypes.c_size_t]

core.ndxlChannelVertex.restype = core.NDXLVertex_p
core.ndxlChannelVertex.argtypes = [core.NDXLChannel_p, core.ctypes.c_size_t]

# ^^^^^ Functions

from .core import *

# Python wrappers vvvvv

class channel:
	"""Represents an independent Wiener process for use in stochastic processes.

	Parameters
	----------
	ptr : NDXLChannel_p
		Pointer to NDXLChannel object.
	params : list
		Python-side metadata associated with the noise channel.

	Attributes
	----------
	_ptr : NDXLChannel_p
		The underlying `C` NDXLChannel pointer.
	_params : list
		`Python list` containing the noise channel's metadata.

	See Also
	--------
	[create_channel][ndxl.network.network.create_channel] : Creating a channel.

	Examples
	--------
	>>> nwk = ndxl.create_network([], [])
	>>> v = nwk.create_vertex(1., dynamics=lambda v, y, t: t, noise=lambda v, y, t: 1.5, channels=ndxl.create_channel())
	>>> def cb(net, t, t_eval, y_eval):
	>>>		t_eval.append(t)
	>>>		y_eval.append(v.state[0])
	>>> nwk.simulate(4., method=ndxl.methods.heun, cb=cb)
	>>> print(f"Times = {nwk.params[0]}")
	>>> print(f"States = {nwk.params[1]}")
	"""
	def __init__(self, ptr, params=None):
		self._ptr = ptr
		self._params = params if params is not None else self.network._clist[self.index][1].value

	def __del__(self):
		"""Destroys the channel wrapper without releasing the actual channel memory.

		Returns
		-------
		None

		Notes
		-----
		This method should be used for destroying a channel without affecting any of its associated vertices, edges, or underlying memory associated with `self._ptr`.
		If the goal is to destroy the object and its underlying memory buffer, use `destroy()` instead.

		See Also
		--------
		[`destroy`][ndxl.channel.channel.destroy] : Destroy the memory associated with this channel.
		"""
		self._ptr = None
		self._params = None

	def __bool__(self):
		return bool(self._ptr)

	def __eq__(self, cnl):
		if isinstance(cnl, channel):
			return self._Int_ptr == cnl._Int_ptr
		return False

	def __ne__(self, cnl):
		if isinstance(cnl, channel):
			return self._Int_ptr != cnl._Int_ptr
		return False

	def __hash__(self):
		return hash(self._Int_ptr)

	def __len__(self):
		return ndxlGetChannelVertexCount(self._ptr) + ndxlGetChannelEdgeCount(self._ptr)

	def __str__(self):
		return "'<ndxl.channel object at " + f"{self._Int_ptr:#0{int(platform.architecture()[0][:-3]) // 4 + 2}X}" + " {'network': " + f"<ndxl.network object at {self.network._Int_ptr:#0{int(platform.architecture()[0][:-3]) // 4 + 2}X}>" + ", 'vertices': " + str(self.vertex_count) + ", 'edges': " + str(self.edge_count) + "}>'"

	def __repr__(self):
		return f"NDXL channel\n===========\n\nNetwork: <ndxl.network object at {self.network._Int_ptr:#0{int(platform.architecture()[0][:-3]) // 4 + 2}X}>\nVertices: {self.vertex_count}\nEdges: {self.edge_count}\n"

	@property
	def _Int_ptr(self):
		"""Gets the raw `C` pointer associated with this channel.

		Returns
		-------
		int
			Integer representation of the underlying `C` NDXLChannel pointer wrapped by this channel.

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
		LP_NDXLChannel
			The NDXLChannel pointer managed by this channel.
		"""
		return self._ptr

	def destroy(self):
		"""Destroys the channel and its wrapped NDXLChannel pointer.

		Returns
		-------
		int
			NDXL_OK if the channel is successfully destroyed, or NDXL_ERR on failure.

		Notes
		-----
		This method should be used for destroying a channel, as it calls the underlying `C` destructor and frees up the alloacted memory.
		If the goal is to release the handle on the memory rather than outright destroy it, use `__del__` instead.
		
		Each NDXLChannel tracks its own Wiener process stack for use in RSwM algorithms in solvers like `heun`.
		It is therefore highly recommended to first ensure that both `self.edge_dimension` and `self.vertex_dimension` return zero before destroying the channel.
		
		Note that vertex and edge objects using this channel are themselves not affected, but their noise channel arrays are.

		See Also
		--------
		[`__del__`][ndxl.channel.channel.__del__] : Destroy the `Python` wrapper without affecting the underlying memory allocations.
		"""
		self.network._Deregister_channel(self.index)
		_res = ndxlDestroyChannel(self._ptr)
		return _res

	@property
	def edge_dimension(self):
		"""Gets the number of edges affected by this channel.

		Returns
		-------
		int
			The number of edges whose `noise` diffusion matrix depends on this channel.
		"""
		return ndxlGetChannelEdgeDimension(self._ptr)

	@property
	def edges(self):
		"""Gets a list of all the edges affected by this channel.

		Returns
		-------
		list
			1D-list containing all the edges dependent on the channel.

		Notes
		-----
		The returned list can be safely iterated over, its elements modified and/or destroyed, without affecting the list indexing.
		"""
		from .edge import edge
		_ne = ndxlGetChannelEdgeDimension(self._ptr)
		return [edge(ndxlChannelEdge(self._ptr, i)) for i in range(_ne)]

	@property
	def index(self):
		"""Gets the unique id (absolute index) of this channel.

		Returns
		-------
		int
			The "how manieth" channel created over its host network's lifetime.

		Notes
		-----
		Not to be confused with `self.position`, which gets the position (relative index) of the channel in its host network's channels array.

		See Also
		--------
		[position][ndxl.channel.channel.position] : Get the position of the channel.
		"""
		return ndxlGetChannelIndex(self._ptr)

	@property
	def network(self):
		"""Gets the host network wherein this channel resides.

		Returns
		-------
		network
			The network that owns this channel.
		"""
		from .network import network as nwk
		return nwk._nwklist[ndxlGetNetworkIndex(ndxlGetChannelNetwork(self._ptr))][0]

	@property
	def params(self):
		"""Gets the extra parameters used by this channel.

		Returns
		-------
		tuple
			Parameters tuple assigned to this channel during creation.

		See Also
		--------
		[`create_channel`][ndxl.network.network.create_channel] : Create a channel.
		"""
		return self._params[-1]

	@property
	def position(self):
		"""Gets the position (relative index) of this channel.

		Returns
		-------
		int
			The position of this channel in its host network's channels array.

		Notes
		-----
		Not to be confused with `self.index`, which gets the id (absolute index) of the channel.

		See Also
		--------
		[index][ndxl.channel.channel.index] : Get the id of the channel.
		"""
		return ndxlGetChannelIndex(self._ptr)

	@property
	def vertex_dimension(self):
		"""Gets the number of vertices affected by this channel.

		Returns
		-------
		int
			The number of vertices whose `noise` diffusion matrix depends on this channel.
		"""
		return ndxlGetChannelVertexDimension(self._ptr)

	@property
	def vertices(self):
		"""Gets a list of all the vertices affected by this channel.

		Returns
		-------
		list
			1D-list containing all the vertices dependent on the channel.

		Notes
		-----
		The returned list can be safely iterated over, its elements modified and/or destroyed, without affecting the list indexing.
		"""
		from .vertex import vertex
		_nv = ndxlGetChannelVertexDimension(self._ptr)
		return [vertex(ndxlChannelVertex(self._ptr, i)) for i in range(_nv)]

	def edge(self, idx):
		"""Gets the edge affected by this channel by a specific relative index.

		Parameters
		----------
		idx : int
			The relative index of the edge to look for in the channel's edge array.

		Returns
		-------
		edge
			The edge whose relative index is `idx`, or `None` if `idx` is greater than or equal to the number of edges affected by the channel.

		See Also
		--------
		[`edge.index`][ndxl.edge.edge.index] : Get the absolute index of a edge.
		[`edge.position`][ndxl.edge.edge.position] : Get the relative index of a edge.
		"""
		_ed = ndxlChannelEdge(self._ptr, idx)
		if _ed:
			return self.network._elist[ndxlGetEdgeIndex(_ed)][0]
		return None

	def vertex(self, idx):
		"""Gets the vertex affected by this channel by a specific relative index.

		Parameters
		----------
		idx : int
			The relative index of the vertex to look for in the channel's vertex array.

		Returns
		-------
		vertex
			The vertex whose relative index is `idx`, or `None` if `idx` is greater than or equal to the number of vertices affected by the channel.

		See Also
		--------
		[`vertex.index`][ndxl.vertex.vertex.index] : Get the absolute index of a vertex.
		[`vertex.position`][ndxl.vertex.vertex.position] : Get the relative index of a vertex.
		"""
		_vert = ndxlChannelVertex(self._ptr, idx)
		if _vert:
			return self.network._vlist[ndxlGetVertexIndex(_vert)][0]
		return None

# ^^^^^ Python wrappers