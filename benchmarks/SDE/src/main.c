#include <math.h>
#include <stdio.h>
#include <stdlib.h>

#define NDXL_STATIC

#include "../include/ndxl.h"

int drift(NDXLVertex* particle, double* dx, double* x, double t, void* p)
{
	double Gamma = ((double*)p)[0];
	dx[0] = -Gamma * x[0];
	return 0;
}

int diffusion(NDXLVertex* particle, double* dg, double* x, double t, void* p)
{
	double sigma = ((double*)p)[1];
	dg[0] = sigma;
	return 0;
}

int main(int argc, char** argv)
{
	double Gs[2] = { 1.5, 1.0 };
	double x0 = -1.0;

	FILE* f_bm = fopen("sde.csv", "w");
	double set_mean = 0.0, set_std = 0.0, sim_mean = 0.0, sim_std = 0.0;
	double t_set[30], t_sim[30], t_set0, t_set1, t_sim0, t_sim1;

	for (char rep = 0; rep < 30; rep++)
	{
		t_set0 = uniTime();
		NDXLNetwork* nwk = ndxlCreateNetwork(0);
		for (int i = 0; i < 1000; i++)
			ndxlCreateVertex(nwk, &x0, 1, drift, diffusion, NULL, 1, NULL, 0.0, 0.0, Gs);
		t_set1 = uniTime();
		t_set[rep] = t_set1 - t_set0;
		set_mean += t_set[rep];
	
		t_sim0 = uniTime();
		ndxlNetworkSimulateHeun(nwk, 14.0, 1e-3, 1e-3, NULL, 0, NULL);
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
	fclose(f_bm);
	return 0;
}