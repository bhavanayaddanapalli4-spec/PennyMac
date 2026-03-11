#!/bin/bash

echo "Packaging Lambda function..."

cd ../lambda

zip ../lambda.zip snapshot_cleanup_lambda.py

echo "Lambda packaged successfully"