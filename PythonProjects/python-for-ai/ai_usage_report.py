model_name = "Demo Model"
request_count = 0
cost_per_request = 0.5
service_active = True
additional_requests = 0
initial_cost = request_count * cost_per_request
updated_count = request_count + additional_requests
updated_cost = updated_count * cost_per_request
cost_difference = updated_cost - initial_cost
print("Initial Cost:", initial_cost)
print("Updated Count:", updated_count)  
print("Updated Cost:", updated_cost)
print("Cost Difference:", cost_difference)