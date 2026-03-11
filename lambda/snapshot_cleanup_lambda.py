import os
import logging
from datetime import datetime, timezone, timedelta

import boto3
from botocore.exceptions import ClientError

logger = logging.getLogger()
logger.setLevel(logging.INFO)

REGION = os.getenv("AWS_REGION", "us-east-1")
SNAPSHOT_RETENTION_DAYS = int(os.getenv("RETENTION_DAYS", "365"))

ec2 = boto3.client("ec2", region_name=REGION)


def lambda_handler(event, context):

    logger.info("Starting EC2 snapshot lifecycle cleanup process")

    cutoff_date = datetime.now(timezone.utc) - timedelta(days=SNAPSHOT_RETENTION_DAYS)

    logger.info(f"Deleting snapshots older than {cutoff_date}")

    deleted_snapshots = 0

    try:
        paginator = ec2.get_paginator("describe_snapshots")

        for page in paginator.paginate(OwnerIds=["self"]):

            for snapshot in page["Snapshots"]:

                snapshot_id = snapshot["SnapshotId"]
                start_time = snapshot["StartTime"]

                if start_time < cutoff_date:

                    try:
                        logger.info(f"Deleting snapshot: {snapshot_id}")

                        ec2.delete_snapshot(
                            SnapshotId=snapshot_id
                        )

                        deleted_snapshots += 1

                    except ClientError as error:

                        logger.error(
                            f"Failed deleting snapshot {snapshot_id} : {error}"
                        )

    except ClientError as error:

        logger.error(f"Error retrieving snapshots: {error}")

    logger.info(f"Snapshot cleanup completed. Deleted {deleted_snapshots} snapshots.")

    return {
        "statusCode": 200,
        "body": f"Deleted {deleted_snapshots} old snapshots"
    }