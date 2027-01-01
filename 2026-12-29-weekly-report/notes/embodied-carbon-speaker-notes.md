# Embodied Carbon Speaker Notes — 2026-12-29

These notes support the four-slide Embodied Carbon section. They are not slide text.

## Device Lifetime-Aware Resource Allocation

This slide is for discussion. Do not propose a final allocation policy, and do not claim that age-aware allocation, endurance-aware accounting, or heterogeneous coefficients are already implemented.

### Hardware heterogeneity vs. device age

Different manufacturing technologies, memory types, capacity densities, or device architectures may result in different embodied carbon coefficients. An older installation date alone does not imply a higher or lower manufacturing carbon coefficient. The diagram uses Hardware Configuration A/B only as illustrative possibilities, not verified laboratory devices. No numerical coefficients are assigned to the old and new devices.

### Remaining nominal lifetime vs. remaining useful life

The remaining nominal lifetime on the diagram is calculated solely from the hypothetical installation date and an identical five-year nominal lifetime. It is not a prediction of actual device health or Remaining Useful Life.

### Amortization vs. remaining useful life

Under fixed straight-line amortization, identical devices with identical total embodied carbon and nominal lifetimes have the same hourly amortization rate regardless of age. An age-dependent amortization policy would require an additional modeling assumption. Do not substitute remaining lifetime into the denominator of the existing GreenCache formula without justification.

### SSD endurance vs. allocated capacity

SSD lifetime may depend on cumulative writes, remaining endurance, and workload behavior. Allocated capacity alone is not a sufficient proxy for SSD wear. DRAM does not follow the same NAND flash write-endurance mechanism.

### Unallocated capacity

Unallocated logical capacity does not eliminate the manufacturing emissions of installed physical hardware. Keep these concepts distinct during discussion:

- Service-level attributed embodied carbon
- Unallocated hardware carbon
- Rack-level physical embodied carbon
- Potential future replacement or avoided procurement emissions

The bottom statement is an open modeling question, not a confirmed research decision: service-level carbon attribution vs. rack-level lifecycle carbon optimization.
