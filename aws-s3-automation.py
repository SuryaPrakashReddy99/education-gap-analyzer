import boto3
from botocore.exceptions import NoCredentialsError, ClientError

# Check the existing buckets in s3
region = "ap-south-1"
s3 = boto3.client("s3")

def list_all_buckets():
    try:
        res = s3.list_buckets()
    except NoCredentialsError:
        print("No credentials found. Create a credentials file under .aws folder")
    except ClientError:
        print("No policy for user")
    else:
        # print(res['Buckets'])
        print("S3 buckets are:")
        for bucket in res['Buckets']:
            print(bucket['Name'])


def create_bucket(bucket_name):
    create_response = s3.create_bucket(Bucket=bucket_name, CreateBucketConfiguration={'LocationConstraint': region})
    print(f"Bucket {bucket_name} created successfully: {create_response}")


def delete_bucket(bucket_name):
    delete_response = s3.delete_bucket(Bucket=bucket_name)
    print(f"Bucket {bucket_name} deleted successfully: {delete_response}")


def upload_file_to_bucket(file_name, bucket_name):
    try:
        upload_res = s3.upload_file(Filename=file_name, Bucket=bucket_name, Key=file_name)
        print(f"File {file_name} successfully uploaded to {bucket_name}: {upload_res}")
    except boto3.exceptions.S3UploadFailedError:
        print(f"No such bucket: {bucket_name}")
    except FileNotFoundError:
        print(f"No such file exist: {file_name}")


def list_objects_in_bucket(bucket_name):
    response = s3.list_objects_v2(Bucket=bucket_name)
    # print(response['Contents'])
    print(f"Objects under bucket {bucket_name}: ")
    for file_obj in response['Contents']:
        print(file_obj['Key'])


def download_object_from_bucket(file_key, bucket_name, download_path):
    res = s3.download_file(bucket_name, file_key, download_path)
    print(f"File {file_key} downloaded under at {download_path}: {res}")


def copy_object(src_bucket, dest_bucket, src_file, dest_file):
    res = s3.copy(Bucket=dest_bucket, CopySource={'Bucket': src_bucket, 'Key': src_file}, Key=dest_file)
    print(f"File {src_file} copied from {src_bucket} to {dest_bucket} as {dest_file}: {res}")


if __name__ == "__main__":
    while True:
        print("##############################")
        print("Welcome to AWS cloud automation script!!!")
        print("Choose an option from below!!!")
        print("1. List all buckets")
        print("2. Create bucket")
        print("3. Delete bucket")
        print("4. Upload a file to bucket")
        print("5. List objects in bucket")
        print("6. Download file from bucket")
        print("7. Copy file from one bucket to another")
        print("0. Quit")
        print("##############################")
        choice = input("Enter your choice: ")
        if choice == '1':
            list_all_buckets()
        elif choice == '2':
            b_name = input("Enter the bucket name to be created: ")
            create_bucket(b_name)
        elif choice == '3':
            b_name = input("Enter the bucket name to be deleted: ")
            delete_bucket(b_name)
        elif choice == '4':
            f_name = input("Enter the file name to be uploaded")
            b_name = input("Enter the bucket name: ")
            upload_file_to_bucket(f_name, b_name)
        elif choice == '5':
            b_name = input("Enter the bucket name: ")
            list_objects_in_bucket(b_name)
        elif choice == '6':
            b_name = input("Enter the bucket name: ")
            fk_name = input("Enter the file key name: ")
            d_path = input("Enter the destination file name: ")
            # d_path = "C:\Users\hp\Downloads\downloaded_file.txt"
            download_object_from_bucket(fk_name, b_name, d_path)
        elif choice == '7':
            src_b_name = input("Enter the source bucket name: ")
            src_fk_name = input("Enter the source file key name: ")
            dest_b_name = input("Enter the destination bucket name: ")
            dest_fk_name = input("Enter the destination file key name: ")
            copy_object(src_b_name, dest_b_name, src_fk_name, dest_fk_name)
        elif choice == '0':
            print("Thanks for using the script, bye!")
            break
        else:
            print("Wrong choice, choose the option from the menu only!!")