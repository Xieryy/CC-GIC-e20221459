# Cloud Lab 6 Submission — S3 Events with AWS Lambda

Copy this template to `cc-lab-YOUR_ID/lab6/README.md` in your own repository. Follow [the instructions](lab6-instruction.md). Put your screenshots in `lab6/images/` and your function code in `lab6/lambda_function.py`.

- **Student name: Im Chheangngim**
- **Student ID: e20221459**
- **Learner Lab user name: voclabs/user5619309=IM_CHHEANGNGIM**
- **Bucket name: my-bucket-400041065288**
- **Date completed: 10/12/2026**
---

## Files sorted by type

![Uploaded file moved into its type folder](images/01-s3-organized.png)

Which files did you upload, and which folders did the function create?

## CloudWatch logs

![CloudWatch log events](images/02-cloudwatch-logs.png)

## Function code

My function code is in [lambda_function.py](lambda_function.py).

---

## Questions

1. Describe, step by step, what happens from the moment you click **Upload** until the log line appears in CloudWatch. Name each AWS service involved.
    - I click Upload in Amazon S3 to add a file to the bucket.
    - Amazon S3 detects the new file and sends a PUT event.
    - The event triggers AWS Lambda and runs the function.
    - Lambda reads the file extension, moves the file into its matching folder, and counts the files.
    - The function prints the results, which are sent to Amazon CloudWatch Logs.
2. Why was the trigger limited to **PUT** events? What would happen with **All object create events**?
    - The trigger was limited to PUT events to prevent Lambda from triggering itself when copying files. If we selected All object create events, the copy operation could trigger Lambda again, causing an error or repeated execution.
3. The function uses `LabRole`. Which two permissions does this role need for the function to work?
    - Amazon S3 access to read, copy, delete, and list objects in the bucket.
    - CloudWatch Logs access to create log streams and write log events.
4. You never started or stopped a server in this lab. Who runs your code, and what do you pay for?
    - AWS Lambda runs my code using AWS managed infrastructure. I only pay for the number of requests and the compute time used, rather than maintaining or paying for a server.

## Problems and how I solved them (optional)

## AI note (optional)

One suggestion an AI tool gave you and how you checked it.

## Clean up

- [x] Lambda function deleted.
- [x] S3 bucket emptied and deleted.