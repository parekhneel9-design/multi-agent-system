from app.agents.validation_agent import ValidationAgent

def test_validation():

    validator = ValidationAgent()

    assert validator.validate(["data"]) == True