import json
import logging

logger = logging.getLogger()
logger.setLevel(logging.INFO)

def handler(event, context):
    logger.info("Received event: " + json.dumps(event))
    
    # Check if the event is from S3
    if 'Records' in event:
        for record in event['Records']:
            if 's3' in record:
                bucket_name = record['s3']['bucket']['name']
                object_key = record['s3']['object']['key']
                logger.info(f"Processing object {object_key} from bucket {bucket_name}")
                # Native processing logic goes here...
                
    return {
        'statusCode': 200,
        'body': json.dumps('Processing complete!')
    }
