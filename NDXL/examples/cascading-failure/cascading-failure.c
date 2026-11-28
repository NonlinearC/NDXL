#include <math.h>
#include <stdio.h>
#include <stdlib.h>

#define NDXL_STATIC

#include "../../include/ndxl.h"

// Swing equation on vertices
int swing(NDXLVertex* node, double* dTheta, double* Theta, double t, void* params)
{
	double p = ((double*)params)[0];
	double I = ((double*)params)[1];
	double coupling = 0.0;
	for (size_t i = 0; i < ndxlGetVertexDegree(node); i++)
	{
		NDXLEdge* edge = ndxlVertexEdge(node, i);
		coupling += ndxlEdgeState(edge)[0] * sin(ndxlGetVertexNeighbourState(node, edge)[0] - Theta[0]);
	}
	dTheta[0] = Theta[1];
	dTheta[1] = p - I * Theta[1] + coupling;
	return 0;
}

// Discrete callback on edges; we will use the same "indexing" idea as the "Failing Vertices" example
int edge_cb(NDXLEdge* edge, double* A, double t, void* params)
{
	double limit = ((double*)params)[0];
	
	// Since all edges use this callback, we can trigger the failure based on `idx`
	// We use `t >= 1` because of accumulated floating point rounding errors (so it will fail somewhere between 1 and 1.003 because h=1e-3)
	if ((t >= 1.0) && (ndxlGetEdgeIndex(edge) == 4))
	{
		// Artificially overload edge so it fails
		A[1] = 2.0;
	}
	else
	{
		// Edge state is split into two parts: the static part A[0] is the coupling strength, and A[1] is the power flow
		A[1] = A[0] * sin(ndxlVertexState(ndxlGetEdgeDestination(edge))[0] - ndxlVertexState(ndxlGetEdgeSource(edge))[0]);
	}
	
	// Check if absolute power flow exceeds limit
	if (fabs(A[1]) >= limit)
	{
		printf("Edge %d failed at t = %f\n", ndxlGetEdgeIndex(edge), t);
		ndxlDestroyEdge(edge);
	}
	return 0;
}

// Output capturing
int nwk_cb(NDXLNetwork* nwk, double t, void* params)
{
	FILE* handle = (FILE*)params;
	fprintf(handle, "%f", t);

	// Since some edges will be deleted, we want to make sure we have the edge whose index corresponds to the CSV header
	size_t eidx = 0;
	NDXLEdge* edge = ndxlNetworkEdge(nwk, 0);
	for (size_t i = 0; i < 7; i++)
	{
		if (ndxlGetEdgeIndex(edge) == i)
		{
			fprintf(handle, ",%f", ndxlEdgeState(edge)[1]);
			edge = ndxlNetworkEdge(nwk, ++eidx);
		}
		else
			fprintf(handle, ",%f", 0);
	}
	fprintf(handle, "\n");
	return 0;
}

int main(int argc, char** argv)
{
	FILE* f_output = fopen("cascfail.csv", "w");
	if (!f_output)
		return 1;
	fprintf(f_output, "t,e1,e2,e3,e4,e5,e6,e7\n");
	NDXLNetwork* nwk = ndxlCreateNetwork(f_output);
	
	// Initial conditions as flat arrays (we will use pointer arithmetic to offset these in vertex creation)
	double Theta0[10] = { 0.8031776440871194, 0.0, 1.076515586764153, 0.0, 0.6863392710509373, 0.0, 0.8031776440871194, 0.0, 1.28131103515625, 0.0 };
	double Params[10] = {  -1.0, 0.1, 1.5, 0.1, -1.0, 0.1, -1.0, 0.1, 1.5, 0.1 };
	
	// Vertex creation (ellipses indicate "similar to above")
	NDXLVertex* load0 = ndxlCreateVertex(nwk, Theta0, 2, swing, NULL, NULL, 0, NULL, 0.0, 0.0, Params);
	NDXLVertex* gen0 = ndxlCreateVertex(nwk, Theta0 + 2, 2, swing, NULL, NULL, 0, NULL, 0.0, 0.0, Params + 2);
	NDXLVertex* load1 = ndxlCreateVertex(nwk, Theta0 + 4, 2, swing, NULL, NULL, 0, NULL, 0.0, 0.0, Params + 4);
	NDXLVertex* load2 = ndxlCreateVertex(nwk, Theta0 + 6, 2, swing, NULL, NULL, 0, NULL, 0.0, 0.0, Params + 6);
	NDXLVertex* gen1 = ndxlCreateVertex(nwk, Theta0 + 8, 2, swing, NULL, NULL, 0, NULL, 0.0, 0.0, Params + 8);
	
	// Prepare state vector and `void* params` of edges
	double A0[2] = { 1.63, 0.0 };
	double E_params = 1.0;
	
	// Define topology
	A0[1] = A0[0] * sin(ndxlVertexState(load0)[0] - ndxlVertexState(gen0)[0]);
	ndxlCreateEdge(gen0, load0, A0, 2, 0.0, 0, NULL, NULL, NULL, 0, edge_cb, 0.0, 0.0, &E_params);
	A0[1] = A0[0] * sin(ndxlVertexState(load0)[0] - ndxlVertexState(load1)[0]);
	ndxlCreateEdge(load1, load0, A0, 2, 0.0, 0, NULL, NULL, NULL, 0, edge_cb, 0.0, 0.0, &E_params);
	A0[1] = A0[0] * sin(ndxlVertexState(load0)[0] - ndxlVertexState(gen1)[0]);
	ndxlCreateEdge(gen1, load0, A0, 2, 0.0, 0, NULL, NULL, NULL, 0, edge_cb, 0.0, 0.0, &E_params);
	A0[1] = A0[0] * sin(ndxlVertexState(gen0)[0] - ndxlVertexState(load1)[0]);
	ndxlCreateEdge(load1, gen0, A0, 2, 0.0, 0, NULL, NULL, NULL, 0, edge_cb, 0.0, 0.0, &E_params);
	A0[1] = A0[0] * sin(ndxlVertexState(gen0)[0] - ndxlVertexState(load2)[0]);
	ndxlCreateEdge(load2, gen0, A0, 2, 0.0, 0, NULL, NULL, NULL, 0, edge_cb, 0.0, 0.0, &E_params);
	A0[1] = A0[0] * sin(ndxlVertexState(load1)[0] - ndxlVertexState(load2)[0]);
	ndxlCreateEdge(load2, load1, A0, 2, 0.0, 0, NULL, NULL, NULL, 0, edge_cb, 0.0, 0.0, &E_params);
	A0[1] = A0[0] * sin(ndxlVertexState(load2)[0] - ndxlVertexState(gen1)[0]);
	ndxlCreateEdge(gen1, load2, A0, 2, 0.0, 0, NULL, NULL, NULL, 0, edge_cb, 0.0, 0.0, &E_params);
	
	ndxlNetworkSimulateNystrom(nwk, 6.0, 1e-3, nwk_cb);
	fclose(f_output);
	return 0;
}