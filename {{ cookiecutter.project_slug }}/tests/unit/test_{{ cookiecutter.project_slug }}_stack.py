import aws_cdk as core
import aws_cdk.assertions as assertions

from {{ cookiecutter.project_slug }}.stacks.{{ cookiecutter.project_slug }} import {{ cookiecutter.__project_class }}

# example tests. To run these tests, uncomment this file along with the example
# resource in cdk_uv_cookiecutter/cdk_uv_cookiecutter_stack.py
def test_sqs_queue_created():
    app = core.App()
    stack = {{ cookiecutter.__project_class }}(app, "{{ cookiecutter.project_name }}")
    template = assertions.Template.from_stack(stack)

#     template.has_resource_properties("AWS::SQS::Queue", {
#         "VisibilityTimeout": 300
#     })
