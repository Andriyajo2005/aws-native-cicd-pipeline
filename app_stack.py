from aws_cdk import (
    Stack,
    aws_s3 as s3,
    aws_lambda as _lambda,
    aws_s3_notifications as s3_notifications,
    RemovalPolicy,
)
from constructs import Construct

class ApplicationStack(Stack):

    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        # 1. Create an S3 Bucket for input data
        input_bucket = s3.Bucket(
            self, "ProcessingInputBucket",
            removal_policy=RemovalPolicy.DESTROY,
            auto_delete_objects=True
        )

        # 2. Create the "Native Processing" Lambda Function
        processor_lambda = _lambda.Function(
            self, "DataProcessorFunction",
            runtime=_lambda.Runtime.PYTHON_3_9,
            handler="index.handler",
            code=_lambda.Code.from_asset("src/processor")
        )

        # Grant Lambda read permissions to the S3 bucket
        input_bucket.grant_read(processor_lambda)

        # 3. Trigger Lambda when new files are uploaded to the S3 bucket
        input_bucket.add_event_notification(
            s3.EventType.OBJECT_CREATED,
            s3_notifications.LambdaDestination(processor_lambda)
        )
