#!/usr/bin/env python3
import os
import aws_cdk as cdk

from pipeline.pipeline_stack import PipelineStack

app = cdk.App()

# Instantiate the pipeline stack.
# Note: In a real environment, you might want to pass specific env variables
# for the AWS account and region, especially for pipelines.
PipelineStack(app, "AwsNativePipelineStack",
    # env=cdk.Environment(account=os.getenv('CDK_DEFAULT_ACCOUNT'), region=os.getenv('CDK_DEFAULT_REGION')),
)

app.synth()
