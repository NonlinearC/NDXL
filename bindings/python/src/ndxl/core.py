from __future__ import annotations

from pathlib import Path
from typing import Union

import copy
import ctypes
import inspect
import numpy as np
import platform
import re
import sys
import traceback

# Load library from relative path
_cwd = Path(__file__).resolve().parent
_sysname = platform.system()
if _sysname == "Windows":
	libname = "NDXL.dll"
elif _sysname == "Linux":
	libname = "libNDXL.so"
elif (_sysname == "Darwin") and (platform.machine() == "x86_64"):
	libname = "libNDXL.dylib"
else:
	raise OSError(f"Unsupported platform: {_sysname}")
lib = ctypes.CDLL(str(_cwd / "lib" / libname))


# Error definitions from library header
NDXL_OK		 	= 0
"""Success indicator.
Returned by functions returning `int` when no errors were encountered during the function's execution.
"""

NDXL_ERR		= -1
"""Failure indicator.
Returned by functions returning `int` when an error was encountered during the function's execution.
In these cases, [`get_last_error_code`][ndxl.core.get_last_error_code] should be used to determine what error was raised, and [`get_last_error_msg`][ndxl.core.get_last_error_msg] for the accompanying human-readable error string.
[`print_error`][ndxl.core.print_error] can also be a suitable choice for quick console output.
"""

NDXL_VALUE_ERR  = 1
"""Invalid value indicator.
Raised by a function when one of its arguments had an invalid value e.g., passing a negative delay to the [`create_edge`][ndxl.network.network.create_edge] function.
"""

NDXL_ARG_ERR	= 2
"""Invalid argument indicator.
Raised by a function when one of its arguments was invalid e.g., calling [`dimension`][ndxl.vertex.vertex.dimension] on a `None` vertex.

Typically, you will not encounter this error if using `NDXL` through the `Python` ABI.
"""

NDXL_SIM_ERR	= 3
"""Simulation failure indicator.
Raised by the [`simulate`][ndxl.network.network.simulate] when an external error is encountered, and one of the callbacks, dynamics, or noise functions returns a nonzero value.
"""


# NDXL object definitions
class NDXLNetwork(ctypes.Structure): pass
NDXLNetwork_p = ctypes.POINTER(NDXLNetwork)

class NDXLChannel(ctypes.Structure): pass
NDXLChannel_p = ctypes.POINTER(NDXLChannel)

class NDXLVertex(ctypes.Structure): pass
NDXLVertex_p = ctypes.POINTER(NDXLVertex)

class NDXLEdge(ctypes.Structure): pass
NDXLEdge_p = ctypes.POINTER(NDXLEdge)


# NDXL core functions
lib.ndxlGetLastErrorCode.restype = ctypes.c_int
lib.ndxlGetLastErrorCode.argtypes = []
ndxlGetLastErrorCode = lib.ndxlGetLastErrorCode

lib.ndxlGetLastErrorMsg.restype = ctypes.c_char_p
lib.ndxlGetLastErrorMsg.argtypes = []
ndxlGetLastErrorMsg = lib.ndxlGetLastErrorMsg

lib.ndxlGetNetworkCount.restype = ctypes.c_size_t
lib.ndxlGetNetworkCount.argtypes = []
ndxlGetNetworkCount = lib.ndxlGetNetworkCount

lib.ndxlPrintError.restype = None
lib.ndxlPrintError.argtypes = []
ndxlPrintError = lib.ndxlPrintError

lib.ndxlRaiseError.restype = None
lib.ndxlRaiseError.argtypes = [ctypes.c_int, ctypes.c_char_p]
ndxlRaiseError = lib.ndxlRaiseError

lib.ndxlGetNetwork.restype = NDXLNetwork_p
lib.ndxlGetNetwork.argtypes = [ctypes.c_size_t]
ndxlGetNetwork = lib.ndxlGetNetwork

lib.ndxlGetNetworkByIndex.restype = NDXLNetwork_p
lib.ndxlGetNetworkByIndex.argtypes = [ctypes.c_size_t]
ndxlGetNetworkByIndex = lib.ndxlGetNetworkByIndex

lib.ndxlGetNetworkCount.restype = ctypes.c_size_t
lib.ndxlGetNetworkCount.argtypes = []
ndxlGetNetworkCount = lib.ndxlGetNetworkCount

def get_last_error_code():
	"""Gets the most recently raised error code.

	Returns
	-------
	int
		The most recently raised error code anywhre in the API.

	Notes
	-----
	This function is often used in conjunction with `get_last_error_msg()` for a full error diagnostic.

	See Also
	--------
	[`get_last_error_msg`][ndxl.core.get_last_error_msg] : Get the human-readable error string associated with the error code.
	"""
	return ndxlGetLastErrorCode()

def get_last_error_msg():
	"""Gets the most recently raised error message.

	Returns
	-------
	str
		The most recently raised error message anywhre in the API.

	Notes
	-----
	This function is often used in conjunction with `get_last_error_code()` for a full error diagnostic.

	See Also
	--------
	[`get_last_error_code`][ndxl.core.get_last_error_code] : Get the error code associated with the error message.
	"""
	return ndxlGetLastErrorMsg().decode('utf-8')

def get_network(idx: int)->NDXLNetwork_p:
	"""Gets the NDXLNetwork object at position `idx` in the underlying network array.

	Parameters
	----------
	idx : int
		Relative index (position) of network in the global array. Must be greater than or equal to zero, and less than `get_network_count()`.

	Returns
	-------
	NDXLNetwork_p
		The NDXLNetwork pointer at position `idx`, or `None` if either `idx` is out of bounds, or no networks exist yet.

	Notes
	-----
	A return value of `None` does not necessarily indicate an error, as no networks could exist yet. If unsure, use `get_last_error_code()` to check.

	See Also
	--------
	[`get_last_error_code`][ndxl.core.get_last_error_code] : Verify that the function raised no internal errors.

	[`get_network_count`][ndxl.core.get_network_count] : Get the total number of existing networks (also the length of the network array).
	"""
	_ptr = ndxlGetNetwork(idx)
	return _ptr if _ptr else None

def get_network_by_index(idx: int)->NDXLNetwork_p:
	"""Gets the NDXLNetwork object whose id is `idx`.

	Parameters
	----------
	idx : int
		Absolute index (id) of the network. Equivalent to calling ndxl.network.index.

	Returns
	-------
	NDXLNetwork_p
		The NDXLNetwork pointer with id equal to `idx`, or `None` if either no network with a matching id is found, or no networks exist yet.

	Notes
	-----
	A return value of `None` does not necessarily indicate an error, as no networks could exist yet. If unsure, use `get_last_error_code()` to check.

	See Also
	--------
	[`get_last_error_code`][ndxl.core.get_last_error_code] : Verify that the function raised no internal errors.

	[`network.index`][ndxl.network.network.index] : Get the unique id of a network.
	"""
	_ptr = ndxlGetNetworkByIndex(idx)
	return _ptr if _ptr else None

def get_network_count()->int:
	"""Gets the number of individual NDXLNetwork objects currently alive.
	
	Returns
	-------
	int
		The number of networks that have not yet been destroyed.
	"""
	return ndxlGetNetworkCount()

def print_error()->None:
	"""Prints the most recent error code and message in an easily readable format.

	Returns
	-------
	None
	"""
	ndxlPrintError()

def raise_error(code: int, msg: str)->None:
	"""Manually sets the library's most recent error.

	Parameters
	----------
	code : int
		Error code to set.
	msg : str
		Error message associated with `code`.

	Returns
	-------
	None

	Notes
	-----
	Allows users to explicitly set an NDXL error code and associated error message. This method is used for experimental purposes and library debugging; use thereof is not recommended.
	"""
	ndxlRaiseError(code, msg.encode('utf-8'))


# Network function prototypes
ndxlCreateNetwork = lib.ndxlCreateNetwork
ndxlDestroyNetwork = lib.ndxlDestroyNetwork
ndxlGetNetworkIndex = lib.ndxlGetNetworkIndex
ndxlGetNetworkNoiseDimension = lib.ndxlGetNetworkNoiseDimension
ndxlGetNetworkOrder = lib.ndxlGetNetworkOrder
ndxlGetNetworkParams = lib.ndxlGetNetworkParams
ndxlGetNetworkSize = lib.ndxlGetNetworkSize
ndxlGetNetworkTime = lib.ndxlGetNetworkTime
ndxlSetNetworkParams = lib.ndxlSetNetworkParams
ndxlGetNetworkPosition = lib.ndxlGetNetworkPosition
ndxlNetworkChannel = lib.ndxlNetworkChannel
ndxlNetworkChannelByIndex = lib.ndxlNetworkChannelByIndex
ndxlNetworkEdge = lib.ndxlNetworkEdge
ndxlNetworkEdgeByIndex = lib.ndxlNetworkEdgeByIndex
ndxlNetworkVertex = lib.ndxlNetworkVertex
ndxlNetworkVertexByIndex = lib.ndxlNetworkVertexByIndex
ndxlNetworkSimulateRalston = lib.ndxlNetworkSimulateRalston
ndxlNetworkSimulateNystrom = lib.ndxlNetworkSimulateNystrom
ndxlNetworkSimulateDopri = lib.ndxlNetworkSimulateDopri
ndxlNetworkSimulateRkck = lib.ndxlNetworkSimulateRkck
ndxlNetworkSimulateEuler = lib.ndxlNetworkSimulateEuler
ndxlNetworkSimulateHeun = lib.ndxlNetworkSimulateHeun
ndxlNetworkSimulateRadau = lib.ndxlNetworkSimulateRadau


# Channel function prototypes
ndxlCreateChannel = lib.ndxlCreateChannel
ndxlDestroyChannel = lib.ndxlDestroyChannel
ndxlGetChannelEdgeDimension = lib.ndxlGetChannelEdgeDimension
ndxlGetChannelIndex = lib.ndxlGetChannelIndex
ndxlGetChannelNetwork = lib.ndxlGetChannelNetwork
ndxlGetChannelParams = lib.ndxlGetChannelParams
ndxlGetChannelPosition = lib.ndxlGetChannelPosition
ndxlGetChannelVertexDimension = lib.ndxlGetChannelVertexDimension
ndxlSetChannelParams = lib.ndxlSetChannelParams
ndxlChannelEdge = lib.ndxlChannelEdge
ndxlChannelVertex = lib.ndxlChannelVertex


# Vertex function prototypes
ndxlCreateVertex = lib.ndxlCreateVertex
ndxlDestroyVertex = lib.ndxlDestroyVertex
ndxlGetVertexCallback = lib.ndxlGetVertexCallback
ndxlGetVertexDegree = lib.ndxlGetVertexDegree
ndxlGetVertexDegreeIn = lib.ndxlGetVertexDegreeIn
ndxlGetVertexDegreeOut = lib.ndxlGetVertexDegreeOut
ndxlGetVertexDimension = lib.ndxlGetVertexDimension
ndxlGetVertexDynamics = lib.ndxlGetVertexDynamics
ndxlGetVertexIndex = lib.ndxlGetVertexIndex
ndxlGetVertexInitialState = lib.ndxlGetVertexInitialState
ndxlGetVertexNeighbour = lib.ndxlGetVertexNeighbour
ndxlGetVertexNeighbourDimension = lib.ndxlGetVertexNeighbourDimension
ndxlGetVertexNeighbourState = lib.ndxlGetVertexNeighbourState
ndxlGetVertexNetwork = lib.ndxlGetVertexNetwork
ndxlGetVertexNoise = lib.ndxlGetVertexNoise
ndxlGetVertexNoiseDimension = lib.ndxlGetVertexNoiseDimension
ndxlGetVertexParams = lib.ndxlGetVertexParams
ndxlGetVertexPosition = lib.ndxlGetVertexPosition
ndxlGetVertexTime = lib.ndxlGetVertexTime
ndxlSetVertexCallback = lib.ndxlSetVertexCallback
ndxlSetVertexDynamics = lib.ndxlSetVertexDynamics
ndxlSetVertexNoise = lib.ndxlSetVertexNoise
ndxlSetVertexParams = lib.ndxlSetVertexParams
ndxlVertexChannel = lib.ndxlVertexChannel
ndxlVertexEdge = lib.ndxlVertexEdge
ndxlVertexHasNeighbour = lib.ndxlVertexHasNeighbour
ndxlVertexState = lib.ndxlVertexState


# Edge function prototypes
ndxlCreateEdge = lib.ndxlCreateEdge
ndxlDestroyEdge = lib.ndxlDestroyEdge
ndxlGetEdgeCallback = lib.ndxlGetEdgeCallback
ndxlGetEdgeDelay = lib.ndxlGetEdgeDelay
ndxlGetEdgeDestination = lib.ndxlGetEdgeDestination
ndxlGetEdgeDimension = lib.ndxlGetEdgeDimension
ndxlGetEdgeDirected = lib.ndxlGetEdgeDirected
ndxlGetEdgeDynamics = lib.ndxlGetEdgeDynamics
ndxlGetEdgeIndex = lib.ndxlGetEdgeIndex
ndxlGetEdgeInitialState = lib.ndxlGetEdgeInitialState
ndxlGetEdgeNetwork = lib.ndxlGetEdgeNetwork
ndxlGetEdgeNoise = lib.ndxlGetEdgeNoise
ndxlGetEdgeNoiseDimension = lib.ndxlGetEdgeNoiseDimension
ndxlGetEdgeParams = lib.ndxlGetEdgeParams
ndxlGetEdgePosition = lib.ndxlGetEdgePosition
ndxlGetEdgeRelativeState = lib.ndxlGetEdgeRelativeState
ndxlGetEdgeSource = lib.ndxlGetEdgeSource
ndxlGetEdgeTime = lib.ndxlGetEdgeTime
ndxlSetEdgeCallback = lib.ndxlSetEdgeCallback
ndxlSetEdgeDynamics = lib.ndxlSetEdgeDynamics
ndxlSetEdgeNoise = lib.ndxlSetEdgeNoise
ndxlSetEdgeParams = lib.ndxlSetEdgeParams
ndxlEdgeChannel = lib.ndxlEdgeChannel
ndxlEdgeConnectsVertex = lib.ndxlEdgeConnectsVertex
ndxlEdgeState = lib.ndxlEdgeState