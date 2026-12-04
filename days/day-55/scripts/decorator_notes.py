class User:
    def __init__(self, name) -> None:
        self.name = name
        self.is_logged_in = False

# Create a decorator to decorate any function that requires authentication

# def is_authenticated_decorator(function):
#     def wrapper():
#         if user.is_logged_in == True: # v1: user is undefined, we need to pass in arguments associated with the passed function
#             function()

#     return wrapper


def is_authenticated_decorator(function):
    def wrapper(*args, **kwargs):
        if args[0].is_logged_in == True:
            print(f"User: {args[0].name} is authenticated")
            function(args[0])  # this will be the create_blog_post function
        else:
            print(f"User: {args[0].name} not authenticated!")

    return wrapper


@is_authenticated_decorator
def create_blog_post(user):  # user is a positional argument so we use *args
    print(f"This is {user.name}'s new blog post.")


user1 = User("Angela")
create_blog_post(user1)

user2 = User("Lesetja")
user2.is_logged_in = True
create_blog_post(user2)
