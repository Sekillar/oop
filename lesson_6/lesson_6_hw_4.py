class BaseStep:
    pass

class LoginStep(BaseStep):
    pass

step = LoginStep()
print(isinstance(step, LoginStep))
print(isinstance(step, BaseStep))
print(isinstance(step, object))
