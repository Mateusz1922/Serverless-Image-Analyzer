import boto3

LOCALSTACK_URL = "http://127.0.0.1:4566"

# Tworzymy klienta do bazy danych
dynamo = boto3.client(
    "dynamodb", 
    endpoint_url=LOCALSTACK_URL,
    region_name="us-east-1",
    aws_access_key_id="test",
    aws_secret_access_key="test"
)

def create_table():
    print("--- Tworzenie tabeli w DynamoDB ---")
    try:
        dynamo.create_table(
            TableName='ImageMetadata',
            KeySchema=[{'AttributeName': 'ImageID', 'KeyType': 'HASH'}],
            AttributeDefinitions=[{'AttributeName': 'ImageID', 'AttributeType': 'S'}],
            ProvisionedThroughput={'ReadCapacityUnits': 5, 'WriteCapacityUnits': 5}
        )
        print("✅ Tabela stworzona!")
    except Exception as e:
        print(f"ℹ️ Tabela już istnieje lub błąd: {e}")

if __name__ == "__main__":
    create_table()