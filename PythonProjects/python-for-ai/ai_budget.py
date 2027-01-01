daily_limit = 100
used_requests = 10
new_requests = 5
service_active = True
blocked = True
remaining = daily_limit - used_requests
fits = new_requests <= remaining
allowed = service_active and not blocked and fits
print("Test-d", remaining, fits, allowed)
used_requests += new_requests

