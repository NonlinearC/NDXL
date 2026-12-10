#include <math.h>
#include <stdio.h>
#include <stdlib.h>

#define NDXL_STATIC

#include "../include/ndxl.h"

double randdbl(double low, double high)
{
	double time = uniTime();
	size_t sec = (size_t)time;
	srand(sec ^ (size_t)((time - sec) * 1e9));
	return low + (high - low) * ((double)rand()) / ((double)RAND_MAX);
}

int acc(NDXLVertex* car, double* dxv_i, double* xv_i, double t, void* p)
{
    double vmax = ((double*)ndxlGetNetworkParams(ndxlGetVertexNetwork(car)))[0];
    double d = ((double*)ndxlGetNetworkParams(ndxlGetVertexNetwork(car)))[1];
    double tanhd = ((double*)ndxlGetNetworkParams(ndxlGetVertexNetwork(car)))[2];
    double a = *(double*)p;
    double x_ahead, x_delayed;
    
    for (size_t i = 0; i < ndxlGetVertexDegree(car); i++)
    {
		NDXLEdge* edge = ndxlVertexEdge(car, i);
        if (ndxlGetVertexNeighbour(car, edge) == car)
        {
            x_delayed = ndxlGetVertexNeighbourState(car, edge)[0];
        }
        else if (car == ndxlGetEdgeDestination(edge))
        {
            x_ahead = ndxlGetVertexNeighbourState(car, edge)[0];
        }
    }
    
    double V = vmax * (tanh(x_ahead - x_delayed - d) + tanhd) / (1.0 + tanhd);
    dxv_i[0] = xv_i[1];
    dxv_i[1] = a * (V - xv_i[1]);
    return 0;
}

int main(int argc, char** argv)
{
    double p[3] = { 60. * (1000. / 3600.), 1.5, 0.0 };
	p[2] = tanh(p[1]);
	double a[20];
	double tau[20];
	NDXLVertex* cars[20];
	
	FILE* f_bm = fopen("dde.csv", "w");
	double set_mean = 0.0, set_std = 0.0, sim_mean = 0.0, sim_std = 0.0;
	double t_set[30], t_sim[30], t_set0, t_set1, t_sim0, t_sim1;
	
	for (char rep = 0; rep < 30; rep++)
	{
		t_set0 = uniTime();
		NDXLNetwork* nwk = ndxlCreateNetwork(&p);
		for (int i = 0; i < 20; i++)
		{
			double xv0[2] = { 5.0 * i, randdbl(10.0, 15.0) };
			a[i] = randdbl(0.1, 0.3);
			tau[i] = randdbl(0.5, 1.5);
			cars[i] = ndxlCreateVertex(nwk, xv0, 2, acc, NULL, NULL, 0, NULL, 0.0, 0.0, &a[i]);
		}
	
		for (int i = 0; i < 20; i++)
		{
			ndxlCreateEdge(cars[i], cars[i], NULL, 0, tau[i], 1, NULL, NULL, NULL, 0, NULL, 0.0, 0.0, NULL);
			ndxlCreateEdge(cars[(i + 1) % 20], cars[i], NULL, 0, tau[i], 1, NULL, NULL, NULL, 0, NULL, 0.0, 0.0, NULL);
		}
		t_set1 = uniTime();
		t_set[rep] = t_set1 - t_set0;
		set_mean += t_set[rep];
	
		t_sim0 = uniTime();
		ndxlNetworkSimulateNystrom(nwk, 100.0, 0.1, NULL);
		t_sim1 = uniTime();
		t_sim[rep] = t_sim1 - t_sim0;
		sim_mean += t_sim[rep];
		ndxlDestroyNetwork(nwk);
	}
	
	set_mean /= 30.0;
	sim_mean /= 30.0;
	for (char rep = 0; rep < 30; rep++)
	{
		double diff = t_set[rep] - set_mean;
		set_std += (diff * diff);
		diff = t_sim[rep] - sim_mean;
		sim_std += (diff * diff);
	}
	
	set_std = sqrt(set_std / 30.0);
	sim_std = sqrt(sim_std / 30.0);
	fprintf(f_bm, "%.15f,%.15f,%.15f,%.15f\n", set_mean, set_std, sim_mean, sim_std);
	return 0;
}