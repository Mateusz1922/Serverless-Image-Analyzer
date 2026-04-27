import boto3
import os
from PIL import Image
from io import BytesIO

LOCALSTACK_URL = "http://127.0.0.1:4566"

# Config - in real case scenario we take it from os.environ
ENDPOINT_URL = "http://127.0.0.1:4566"
BUCKET_NAME = "terraform-managed-images" # Nazwa z Twojego main.tf
TABLE_NAME = "TerraformImageMetadata"     # Nazwa z Twojego main.tf

# Clients initialization
s3 = boto3.client("s3", 
                  endpoint_url=ENDPOINT_URL, 
                  region_name="us-east-1",
                  aws_access_key_id="test",
                  aws_secret_access_key="test"
                )
dynamo = boto3.resource("dynamodb", 
                        endpoint_url=ENDPOINT_URL, 
                        region_name="us-east-1",
                        aws_access_key_id="test",
                        aws_secret_access_key="test"
                    )

table = dynamo.Table(TABLE_NAME)

def process_image(image_key):
    print(f"--- Processing: {image_key} ---")

    # 1. load file from S3 do memory
    response = s3.get_object(Bucket=BUCKET_NAME, Key=image_key)
    img_content = response["Body"].read()

    # Image analysis (Pillow)
    with Image.open(BytesIO(img_content)) as img:
        width, height = img.size
        img_format = img.format
        print(f"Size: {width}x{height}, Format: {img_format}")
    
    # Save metadata to DynamoDB 
    table.put_item(
        Item = {
            "ImageID": image_key,
            "Width": width,
            "Height": height,
            "Format": img_format,
            "Status": "PROCESSED"
        }
    )
    print("Metadata saved in database.")

def upload_test_image(file_path):
    file_name = os.path.basename(file_path)
    print(f"Sending {file_name} to S3...")
    s3.upload_file(file_path, BUCKET_NAME, file_name)
    return file_name

if __name__ == "__main__":
    # Test workflow
    # 1. Ensure that you have any .jpg file in the folder
    try:
        # Path to any picture on the disk
        pyzy = upload_test_image(r"C:\Users\Mateusz\Desktop\pyzy.jpg")
        process_image(pyzy)
    except Exception as e:
        print(f"Something went wrong: {e}")