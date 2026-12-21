def check_user_access(user_role, user_config):
    if user_role == "admin":
        print("Access granted")

    if user_role != "admin":
        raise PermissionError("Access denied: Only admin can access this feature")

    if user_config is None:
       raise ValueError("warning missing configuration")

    

def compare_data (list_a, list_b):
    if list_a == list_b:
        return "lists are identical in content"
    return "lists differ"


check_user_access("admin",None)
print(compare_data([1, 2, 3], [1, 2, 3]))
