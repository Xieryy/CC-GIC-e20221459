# Cloud Lab 5 Submission — AWS Database Lab

- **Student name: Im Chheangngim**
- **Student ID: e20221459**
- **Learner Lab user name: voclabs/user5619309=IM_CHHEANGNGIM**
- **Date completed: 28/11/2026**

Make sure resource names, statuses and endpoints are readable in every screenshot. Never show your database passwords or the AWS access key, secret key or session token.

---

## 1. Security Group Rules

`aws-database-options-security-group` with its inbound rules (SSH port 22, Custom TCP ports 8000 and 5173) and its outbound rule.

![Security group rules](images/01-security-group.png)
![Security group outbound rules](images/outbound-rule.png)

## 2. EC2 Instance Running

`aws-database-options-lab-instance` in the **Running** state with `aws-database-options-security-group` attached.

![EC2 instance running](images/02-ec2-running.png)

## 3. S3 Bucket

Your `clab-imagestore-…` bucket with its public access settings and bucket policy visible.

![S3 bucket permissions](images/03-s3-bucket.png)

## 4. RDS DB Instance

`aws-dbo-sql` with the status **Available** and its endpoint visible.

![RDS DB instance](images/04-rds-sql.png)

## 5. Aurora DB Status

The `aws-dbo-aurora` cluster with the status **Available** and its writer and reader endpoints visible.

![Aurora DB status](images/05-aurora-cluster.png)

## 6. DynamoDB Table

The `posts` table with the status **Active** and its partition key `post_id` visible.

![DynamoDB table](images/06-dynamodb-table.png)

## 7. Application Configuration and Testing

The EC2 instance terminal after `npm start`, showing that the application started.

![Application started in the terminal](images/07-app-start.png)

The application running in your browser at `http://<Public_IP_of_EC2>:5173`, with the address bar visible.

![Application in the browser](images/08-app-browser.png)

## 8. Final Infrastructure

One collage of the resources you created: EC2 instance, security group, RDS and Aurora databases, DynamoDB table and S3 bucket.

![Final infrastructure](images/09-final-infrastructure.png)

## 9. Signup and Sample Post

The signup or login page and a sample post you created.

![Signup and sample post](images/10-signup-post.png)
![Sample post](images/10-post-sample.png)

## Errors and troubleshooting (optional)

---

## Questions

1. Signup writes to the Aurora **writer** endpoint and login reads from the **reader** endpoint. Your cluster has no Aurora Replica. Which instance answers the reader endpoint, and why does the application still work?
   - The **primary (writer) DB instance** answers the reader endpoint when no Aurora Replicas exist. Because Aurora automatically routes reader endpoint connections to the writer instance in a single-instance cluster, `/login` still reads from `users` and the app works normally.

2. A post is split between the `user_post` table in RDS and the `posts` table in DynamoDB. What does each one store, and how does `/get_posts` join them?
   - **`user_post` (RDS):** Stores the relational mapping `id`  and `username`.
   - **`posts` (DynamoDB):** Stores the post details `post_id`, `title`, `content`, and optional `media`.
   - **How `/get_posts` joins them:** It queries `SELECT id, username FROM user_post` from RDS, then loops over each row to fetch the matching item from DynamoDB via `table.get_item(Key={'post_id': post_id})` and merges `username` into the returned post object.

3. The post ID is the username followed by the time (`%H:%M:%S`). What happens if the same user publishes two posts in the same second, or on two different days at the same time?
   - Both posts generate the **same `id`** because `%H:%M:%S` has no date and only 1-second precision. Since `id` is the `PRIMARY KEY` of `user_post`, the second `INSERT` fails with a duplicate primary key error.

4. Why does the post content go into DynamoDB instead of a SQL table, according to the lab's database design?
   - Post data can vary from post to post, some posts include an optional `media` URL while others do not. **DynamoDB** supports flexible, schema-less attributes without requiring fixed columns for every post.

5. The `users` table stores the password exactly as the user typed it, and the S3 bucket allows anyone to read its objects. Name one risk of each choice.
   - **Plaintext passwords in `users`:** Any database leak, SQL injection, or unauthorized DB access immediately exposes every user's real password.
   - **Public-read S3 bucket:** Anyone on the internet who knows or guesses an object's URL can read and download files from the bucket, even if they were meant to be private.

## Clean up

- [x] EC2 instance terminated and `aws-database-options-security-group` deleted.
- [x] RDS instance `aws-dbo-sql` and Aurora cluster `aws-dbo-aurora` deleted.
- [x] S3 bucket emptied and deleted.
- [x] DynamoDB table `posts` deleted.
