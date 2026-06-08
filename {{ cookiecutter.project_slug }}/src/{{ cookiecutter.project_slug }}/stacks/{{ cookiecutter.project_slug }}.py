from aws_cdk import Stack

class {{ cookiecutter.__project_class }}(Stack):
    def __init__(self, scope, id, **kwargs):
        super().__init__(scope, id, **kwargs)
