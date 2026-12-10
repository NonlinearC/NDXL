#include "integration.h"

// Integration vvvvv

const int __ndxlIntegrateHeun(NDXLNetwork* _Network, double* _Errsum)
{
    // Algorithm variables
    size_t i, j, k, nidx;
    NDXLVertex* vert;
    NDXLEdge* edge;
    double atol, rtol, err;

    // -----STAGE 1-----

    // Iterate over vertices
    for (i = 0; i < _Network->nv; i++)
    {
        vert = _Network->vertices[i];
        if (vert->dynamics)
        {
            if (vert->dynamics(vert, _Network->rkf[0] + vert->nidx, _Network->state + vert->nidx, vert->time, vert->params))
            {
                __ndxlSetLastError(NDXL_SIM_ERR, "ndxlNetworkSimulateEuler: external error encountered in vertex dynamics call.");
                return NDXL_ERR;
            }
        }

        if (vert->noise)
        {
            if (vert->noise(vert, vert->rkg[0], _Network->state + vert->nidx, vert->time, vert->params))
            {
                __ndxlSetLastError(NDXL_SIM_ERR, "ndxlNetworkSimulateEuler: external error encountered in vertex noise call.");
                return NDXL_ERR;
            }
        }

        // Update network stage equation in same loop
        for (j = 0; j < vert->dimension; j++)
        {
            nidx = vert->nidx + j;
            _Network->stage_state[1][nidx] = _Network->state[nidx] + _Network->h * _Network->rkf[0][nidx];
            for (k = 0; k < vert->nc; k++)
                _Network->stage_state[1][nidx] += vert->channels[k]->channel->dw * vert->rkg[0][j * vert->nc + k];
        }
    }

    // Iterate over edges
    for (i = 0; i < _Network->ne; i++)
    {
        edge = _Network->edges[i];
        if (edge->dynamics)
        {
            if (edge->dynamics(edge, _Network->rkf[0] + edge->nidx, _Network->state + edge->nidx, edge->time, edge->params))
            {
                __ndxlSetLastError(NDXL_SIM_ERR, "ndxlNetworkSimulateEuler: external error encountered in edge dynamics call.");
                return NDXL_ERR;
            }
        }

        if (edge->noise)
        {
            if (edge->noise(edge, edge->rkg[0], _Network->state + edge->nidx, edge->time, edge->params))
            {
                __ndxlSetLastError(NDXL_SIM_ERR, "ndxlNetworkSimulateEuler: external error encountered in edge noise call.");
                return NDXL_ERR;
            }
        }

        // Update network stage equation in same loop
        for (j = 0; j < edge->dimension; j++)
        {
            nidx = edge->nidx + j;
            _Network->stage_state[1][nidx] = _Network->state[nidx] + _Network->h * _Network->rkf[0][nidx];
            for (k = 0; k < edge->nc; k++)
                _Network->stage_state[1][nidx] += edge->channels[k]->channel->dw * edge->rkg[0][j * edge->nc + k];
        }
    }

    // Increment stage counter
    _Network->stage = 1;

    // -----STAGE 2-----

    // Iterate over vertices
    for (i = 0; i < _Network->nv; i++)
    {
        vert = _Network->vertices[i];
        if (vert->dynamics)
        {
            if (vert->dynamics(vert, _Network->rkf[1] + vert->nidx, _Network->stage_state[1] + vert->nidx, vert->time + _Network->h, vert->params))
            {
                __ndxlSetLastError(NDXL_SIM_ERR, "ndxlNetworkSimulateHeun: external error encountered in vertex dynamics call.");
                return NDXL_ERR;
            }
        }

        if (vert->noise)
        {
            if (vert->noise(vert, vert->rkg[1], _Network->stage_state[1] + vert->nidx, vert->time + _Network->h, vert->params))
            {
                __ndxlSetLastError(NDXL_SIM_ERR, "ndxlNetworkSimulateHeun: external error encountered in vertex noise call.");
                return NDXL_ERR;
            }
        }

        // Update network stage equation in same loop
        for (j = 0; j < vert->dimension; j++)
        {
            nidx = vert->nidx + j;
            _Network->stage_state[0][nidx] = _Network->state[nidx] + 0.5 * _Network->h * (_Network->rkf[0][nidx] + _Network->rkf[1][nidx]);
            for (k = 0; k < vert->nc; k++)
                _Network->stage_state[0][nidx] += 0.5 * vert->channels[k]->channel->dw * (vert->rkg[0][j * vert->nc + k] + vert->rkg[1][j * vert->nc + k]);
            atol = (vert->atol ? vert->atol : _Network->atol);
            rtol = (vert->rtol ? vert->rtol : _Network->rtol);
            err = (atol + rtol * fmax(fabs(_Network->stage_state[0][nidx]), fabs(_Network->state[nidx]))) / (_Network->stage_state[0][nidx] - _Network->stage_state[1][nidx]);
            *_Errsum += (err * err);
        }
    }

    // Iterate over edges
    for (i = 0; i < _Network->ne; i++)
    {
        edge = _Network->edges[i];
        if (edge->dynamics)
        {
            if (edge->dynamics(edge, _Network->rkf[1] + edge->nidx, _Network->stage_state[1] + edge->nidx, edge->time + _Network->h, edge->params))
            {
                __ndxlSetLastError(NDXL_SIM_ERR, "ndxlNetworkSimulateHeun: external error encountered in edge dynamics call.");
                return NDXL_ERR;
            }
        }

        if (edge->noise)
        {
            if (edge->noise(edge, edge->rkg[1], _Network->stage_state[1] + edge->nidx, edge->time + _Network->h, edge->params))
            {
                __ndxlSetLastError(NDXL_SIM_ERR, "ndxlNetworkSimulateHeun: external error encountered in edge noise call.");
                return NDXL_ERR;
            }
        }

        // Update network stage equation in same loop
        for (j = 0; j < edge->dimension; j++)
        {
            nidx = edge->nidx + j;
            _Network->stage_state[0][nidx] = _Network->state[nidx] + 0.5 * _Network->h * (_Network->rkf[0][nidx] + _Network->rkf[1][nidx]);
            for (k = 0; k < edge->nc; k++)
                _Network->stage_state[0][nidx] += 0.5 * edge->channels[k]->channel->dw * (edge->rkg[0][j * edge->nc + k] + edge->rkg[1][j * edge->nc + k]);
            atol = (edge->atol ? edge->atol : _Network->atol);
            rtol = (edge->rtol ? edge->rtol : _Network->rtol);
            err = (atol + rtol * fmax(fabs(_Network->stage_state[0][nidx]), fabs(_Network->state[nidx]))) / (_Network->stage_state[0][nidx] - _Network->stage_state[1][nidx]);
            *_Errsum += (err * err);
        }
    }

    // Reset stage counter and return success
    _Network->stage = 0;
    return NDXL_OK;
}

// ^^^^^ Integration
