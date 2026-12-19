class InputValidation:
    def __init__(self):
        pass
    
    def validate_input(State):
        Query:str = State["Query"]
        #given a query validate that it is valid

        #conditions for valid:
        #not empty, not white spaces only, not too long
        if (not Query) or (not Query.strip()) or (len(Query) >= 200):
            return False
        else:
            return True
    
