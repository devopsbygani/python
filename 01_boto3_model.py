# importing boto
import boto3

# creating a client.
ec2 = boto3.client('s3')

# creating s3 bucket.
response = client.create_bucket(
    Bucket='devgani-roboshop-dev'
)
print(response)

