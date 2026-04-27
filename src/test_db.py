import boto3

# Connection
db = boto3.resource("dynamodb",
                    endpoint_url="http://127.0.0.1:4566",
                    region_name="us-east-1",
                    aws_access_key_id="test",
                    aws_secret_access_key="test")

table = db.Table("TerraformImageMetadata")

try:
    # Saving try
    table.put_item(Item={"ImageID": "test-1", "Status": "Working"})

    # Reading try
    response = table.get_item(Key={"ImageID": "test-1"})
    print(f"Success! Data in the database: {response["Item"]}")
except Exception as e:
    print(f"Error: {e}")