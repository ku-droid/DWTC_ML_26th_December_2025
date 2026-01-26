def role_required(role):
    def decorator(func):
        def wrapper(current_user, *args, **kwargs):
            if current_user.get("role", "User") in role:
                print("permission granted")
                output = func(current_user, *args, **kwargs)
                return output
            else:
                print("Permission Denied")

        return wrapper

    return decorator


current_user = {"id": 1, "role": "user", "username": "kbogati"}


@role_required(["admin"])
def delete_user(current_user, id):
    """
    Hello there i am deleting everything here
    """
    print(f"User deleted for id {id}")


@role_required(["user", "admin"])
def view(current_user):
    print("View accessed")


# delete_user(current_user=current_user, id=10)
view(current_user=current_user)
