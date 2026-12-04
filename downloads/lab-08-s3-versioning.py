# LAB ASSIGNMENT NO. 8 — CREATE S3 BUCKET AND EXPLORE VERSIONING
# Problem Statement:
# Create Buckets on AWS and explore versioning option on AWS console.
#
# NOTE:
# This is an AWS Management Console practical and has no standalone Python
# program. The .py extension is provided as requested; the file contains the
# full practical procedure in Python comments.
#
# PROCEDURE:
# 1. Sign in to AWS Management Console and open Amazon S3.
# 2. Select Create bucket. Enter a globally unique bucket name and select Region.
# 3. Keep Block all public access enabled and create the bucket.
# 4. Open the bucket -> Properties -> Bucket Versioning -> Edit.
# 5. Select Enable and save changes.
# 6. Open Objects -> Upload. Upload a file named sample.txt.
# 7. Modify sample.txt and upload it again using the same object key.
# 8. Enable Show versions in the Objects view and verify multiple versions
#    and their version IDs.
#
# KEY CONCEPTS:
# S3 bucket, object, bucket versioning and delete marker.
#
# WORKING:
# When the same object key is uploaded repeatedly to a versioning-enabled
# bucket, S3 preserves earlier versions and creates a new version. A normal
# delete generally adds a delete marker instead of permanently removing
# previous versions.
