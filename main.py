from agents.coordinator import handle_request

user_input="Plan a week long trip to Paris"
response=handle_request(user_input)
print("Planned Steps:", response)