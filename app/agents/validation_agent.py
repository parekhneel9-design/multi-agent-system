class ValidationAgent:

    def validate(self, result):

        if result is None:
            return False

        if len(result) == 0:
            return False

        return True