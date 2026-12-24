# Marginal cost = gas price / efficiency + (emissions factor / efficiency) x carbon price + other running costs
mwh_per_therm = 0.029307
gas_price_pence_therm = 172
power_price_mwh = 142.35
emissions_factor_tonne_mwh = 0.184
carbon_allowance_pounds_tonnes = 63
other_running_costs_mwh  = 3

efficiency = {
    'ccgt': 0.5, 
    'ocgt': 0.35
}
carbon_price = {
    'gas': 0.00331*1000,
    'petroleum': 0.05280,
    'coal': 1.54790
}


power_price_per_mwh = 142.35
gas_price__pounds_mwh = (gas_price_pence_therm / 100) * (1/mwh_per_therm)

fuel_cost = (gas_price__pounds_mwh/ efficiency['ccgt']) 
carbon_cost_ccgt = (emissions_factor_tonne_mwh / efficiency['ccgt']) * (carbon_allowance_pounds_tonnes + carbon_price['gas']* (1/emissions_factor_tonne_mwh))
cost_ccgt = fuel_cost+ carbon_cost_ccgt + other_running_costs_mwh

profit_ccgt_mwh = power_price_mwh - cost_ccgt
print(f'Profit for CCGT: {profit_ccgt_mwh}')

#Calculate profit for OCGT
fuel_cost_ocgt = (gas_price__pounds_mwh/ efficiency['ocgt']) 

carbon_cost_ocgt = (emissions_factor_tonne_mwh / efficiency['ocgt']) * (carbon_allowance_pounds_tonnes + carbon_price['gas']* (1/emissions_factor_tonne_mwh))
cost_ocgt = fuel_cost_ocgt + carbon_cost_ocgt + other_running_costs_mwh         
profit_ocgt_mwh = power_price_mwh - cost_ocgt
print(f'Profit for OCGT: {profit_ocgt_mwh}')