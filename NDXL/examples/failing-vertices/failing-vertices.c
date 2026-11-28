#include <stdio.h>
#include <stdlib.h>

#define NDXL_STATIC

#include "../../include/ndxl.h"

double randdbl(double low, double high)
{
	double time = uniTime();
	size_t sec = (size_t)time;
	srand(sec ^ (size_t)((time - sec) * 1e9));
	return low + (high - low) * ((double)rand()) / ((double)RAND_MAX);
}

int dynamics(NDXLVertex* vert, double* dx, double* x, double t, void* p)
{
	dx[0] = x[0] * t;
	return 0;
}

int callback(NDXLVertex* vert, double* x, double t, void* p)
{
	// Extract limit and ID from `void* params`
	double limit = *(double*)p;
	
	if (x[0] >= limit)
	{
		printf("Vertex %d destroyed at t = %f\n", ndxlGetVertexIndex(vert), t);
		ndxlDestroyVertex(vert);
	}
	
	// Importantly, we do not operate on `vert` after it has been destroyed
	return 0;
}

int main(int argc, char** argv)
{
	NDXLNetwork* nwk = ndxlCreateNetwork(NULL);
	
	// Prepare initial state and space for each vertex's `void* params`
	double x0 = 1.0;
	double ulim[10];
	
	// Create vertices
	for (int i = 0; i < 10; i++)
	{
		ulim[i] = randdbl(0.5, 7.0);
		ndxlCreateVertex(nwk, &x0, 1, dynamics, NULL, NULL, 0, callback, 0.0, 0.0, ulim + i);
	}
	
	ndxlNetworkSimulateRalston(nwk, 2.0, 1e-3, NULL);
	printf("After simulation, network has %d vertices left\n", ndxlGetNetworkOrder(nwk));

	return 0;
}