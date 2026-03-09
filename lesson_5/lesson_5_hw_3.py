# class HasText:
#     def __init__(self, desired_string):
#         self.desired_string = desired_string
#
#     def __call__(self, overall_text):
#         if self.desired_string in overall_text:
#             print("True")
#             return True
#         else:
#             print("False")
#             return False
#
#
# assert HasText("Success")("Test passed: Success")
# assert HasText("Error")("All OK")

class HasText:
    def __init__(self, desired_string):
        self.desired_string = desired_string

    def __call__(self, overall_text):
        return self.desired_string in overall_text

assert HasText("Success")("Test passed: Success")
assert HasText("Error")("All OK")