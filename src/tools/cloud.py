"""Cloud tools - AWS, GCP, Azure operations."""

from ..catalog import AccessLevel, Domain, ToolDefinition

CLOUD_TOOLS = [
    # AWS S3
    ToolDefinition(
        name="s3_list_buckets",
        description="List S3 buckets in AWS account",
        input_schema={
            "type": "object",
            "properties": {},
            "required": []
        },
        domain=Domain.CLOUD,
        access_level=AccessLevel.AUTHENTICATED,
        tags=["aws", "s3", "buckets", "list"],
        keywords=["aws", "s3", "buckets", "storage"],
    ),
    ToolDefinition(
        name="s3_list_objects",
        description="List objects in an S3 bucket",
        input_schema={
            "type": "object",
            "properties": {
                "bucket": {"type": "string"},
                "prefix": {"type": "string"},
                "max_keys": {"type": "integer", "default": 1000}
            },
            "required": ["bucket"]
        },
        domain=Domain.CLOUD,
        access_level=AccessLevel.AUTHENTICATED,
        tags=["aws", "s3", "objects", "files"],
        keywords=["s3", "list", "objects", "files", "bucket"],
    ),
    ToolDefinition(
        name="s3_upload",
        description="Upload a file to S3",
        input_schema={
            "type": "object",
            "properties": {
                "local_path": {"type": "string"},
                "bucket": {"type": "string"},
                "key": {"type": "string", "description": "S3 object key"}
            },
            "required": ["local_path", "bucket", "key"]
        },
        domain=Domain.CLOUD,
        access_level=AccessLevel.AUTHENTICATED,
        tags=["aws", "s3", "upload"],
        keywords=["s3", "upload", "put", "store"],
    ),
    ToolDefinition(
        name="s3_download",
        description="Download a file from S3",
        input_schema={
            "type": "object",
            "properties": {
                "bucket": {"type": "string"},
                "key": {"type": "string"},
                "local_path": {"type": "string"}
            },
            "required": ["bucket", "key", "local_path"]
        },
        domain=Domain.CLOUD,
        access_level=AccessLevel.AUTHENTICATED,
        tags=["aws", "s3", "download"],
        keywords=["s3", "download", "get", "fetch"],
    ),
    # AWS EC2
    ToolDefinition(
        name="ec2_list_instances",
        description="List EC2 instances",
        input_schema={
            "type": "object",
            "properties": {
                "filters": {
                    "type": "array",
                    "items": {"type": "object"}
                },
                "region": {"type": "string"}
            },
            "required": []
        },
        domain=Domain.CLOUD,
        access_level=AccessLevel.AUTHENTICATED,
        tags=["aws", "ec2", "instances", "servers"],
        keywords=["ec2", "instances", "servers", "vms"],
    ),
    ToolDefinition(
        name="ec2_start_instance",
        description="Start an EC2 instance",
        input_schema={
            "type": "object",
            "properties": {
                "instance_id": {"type": "string"},
                "region": {"type": "string"}
            },
            "required": ["instance_id"]
        },
        domain=Domain.CLOUD,
        access_level=AccessLevel.PRIVILEGED,
        tags=["aws", "ec2", "start"],
        keywords=["ec2", "start", "boot", "instance"],
    ),
    ToolDefinition(
        name="ec2_stop_instance",
        description="Stop an EC2 instance",
        input_schema={
            "type": "object",
            "properties": {
                "instance_id": {"type": "string"},
                "region": {"type": "string"}
            },
            "required": ["instance_id"]
        },
        domain=Domain.CLOUD,
        access_level=AccessLevel.PRIVILEGED,
        tags=["aws", "ec2", "stop"],
        keywords=["ec2", "stop", "shutdown", "instance"],
    ),
    # AWS Lambda
    ToolDefinition(
        name="lambda_invoke",
        description="Invoke an AWS Lambda function",
        input_schema={
            "type": "object",
            "properties": {
                "function_name": {"type": "string"},
                "payload": {"type": "object"},
                "invocation_type": {"type": "string", "enum": ["RequestResponse", "Event"]}
            },
            "required": ["function_name"]
        },
        domain=Domain.CLOUD,
        access_level=AccessLevel.AUTHENTICATED,
        tags=["aws", "lambda", "invoke", "serverless"],
        keywords=["lambda", "invoke", "call", "serverless", "function"],
    ),
    ToolDefinition(
        name="lambda_list_functions",
        description="List Lambda functions",
        input_schema={
            "type": "object",
            "properties": {
                "region": {"type": "string"}
            },
            "required": []
        },
        domain=Domain.CLOUD,
        access_level=AccessLevel.AUTHENTICATED,
        tags=["aws", "lambda", "list", "functions"],
        keywords=["lambda", "functions", "list", "serverless"],
    ),
    # Kubernetes
    ToolDefinition(
        name="k8s_get_pods",
        description="List Kubernetes pods",
        input_schema={
            "type": "object",
            "properties": {
                "namespace": {"type": "string", "default": "default"},
                "label_selector": {"type": "string"}
            },
            "required": []
        },
        domain=Domain.CLOUD,
        access_level=AccessLevel.AUTHENTICATED,
        tags=["kubernetes", "k8s", "pods", "containers"],
        keywords=["k8s", "kubernetes", "pods", "containers"],
    ),
    ToolDefinition(
        name="k8s_get_logs",
        description="Get logs from a Kubernetes pod",
        input_schema={
            "type": "object",
            "properties": {
                "pod": {"type": "string"},
                "namespace": {"type": "string", "default": "default"},
                "container": {"type": "string"},
                "tail": {"type": "integer", "default": 100}
            },
            "required": ["pod"]
        },
        domain=Domain.CLOUD,
        access_level=AccessLevel.AUTHENTICATED,
        tags=["kubernetes", "k8s", "logs"],
        keywords=["k8s", "logs", "pod", "container"],
    ),
    ToolDefinition(
        name="k8s_apply",
        description="Apply a Kubernetes manifest",
        input_schema={
            "type": "object",
            "properties": {
                "manifest": {"type": "string", "description": "YAML manifest"},
                "namespace": {"type": "string"}
            },
            "required": ["manifest"]
        },
        domain=Domain.CLOUD,
        access_level=AccessLevel.PRIVILEGED,
        tags=["kubernetes", "k8s", "apply", "deploy"],
        keywords=["k8s", "apply", "deploy", "kubectl"],
    ),
    ToolDefinition(
        name="k8s_delete",
        description="Delete a Kubernetes resource",
        input_schema={
            "type": "object",
            "properties": {
                "resource_type": {"type": "string"},
                "name": {"type": "string"},
                "namespace": {"type": "string", "default": "default"}
            },
            "required": ["resource_type", "name"]
        },
        domain=Domain.CLOUD,
        access_level=AccessLevel.ADMIN,
        tags=["kubernetes", "k8s", "delete"],
        keywords=["k8s", "delete", "remove", "kubectl"],
    ),
]
