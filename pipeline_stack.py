from aws_cdk import (
    Stack,
    aws_codecommit as codecommit,
    pipelines as pipelines,
)
from constructs import Construct
from application.app_stack import ApplicationStack
from aws_cdk import Stage

class AppStage(Stage):
    def __init__(self, scope: Construct, id: str, **kwargs):
        super().__init__(scope, id, **kwargs)
        # Add the application stack to this deployment stage
        ApplicationStack(self, "DataProcessingAppStack")

class PipelineStack(Stack):

    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        # 1. Create a new CodeCommit repository
        repo = codecommit.Repository(
            self, "AwsNativePipelineRepo",
            repository_name="AwsNativePipelineRepo",
            description="Repository for AWS Native CI/CD Pipeline project."
        )

        # 2. Define the CodePipeline and Build Step
        pipeline = pipelines.CodePipeline(
            self, "Pipeline",
            pipeline_name="DataProcessingPipeline",
            synth=pipelines.ShellStep(
                "Synth",
                input=pipelines.CodePipelineSource.code_commit(repo, "main"),
                commands=[
                    "npm install -g aws-cdk",
                    "pip install -r requirements.txt",
                    "cdk synth"
                ]
            )
        )

        # 3. Add the application deployment stage to the pipeline
        pipeline.add_stage(AppStage(self, "DeployApplication"))
