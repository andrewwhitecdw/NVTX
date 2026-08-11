/* Regression test: nvToolsExtCounters.h must be includable on its own. */
#define NVTX_NO_IMPL
#include "nvtx3/nvToolsExtCounters.h"

int main(void)
{
    nvtxDomainHandle_t domain = 0;
    (void)domain;
    (void)NVTX_STATIC_CAST(uint64_t, 1);
    return 0;
}
