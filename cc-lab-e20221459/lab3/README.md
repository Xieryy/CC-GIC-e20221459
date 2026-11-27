# Cloud Lab 3 Submission — AWS Storage Options

- **Student name: Im Chheangngim**
- **Student ID: e20221459**
- **Learner Lab user name: voclabs/user5619309=IM_CHHEANGNGIM**
- **Date completed: 27/11/2026**

---

## Part 2.1 — Amazon S3

### Bucket list

![S3 bucket list](Images/01-s3-bucket-list.png)

### Uploaded files

![Objects in the bucket](Images/02-s3-objects.png)

### Static website

![Static website in the browser](Images/03-s3-website.png)

---

## Part 2.2 — Amazon EBS

### Volumes page

![Backup Volume in use](Images/04-ebs-volumes.png)

### Attached volume (`lsblk`)

![lsblk output](Images/05-ebs-lsblk.png)

Which device name did your volume get (`xvdf`, `nvme1n1`, ...)?

- `nvme1n1` (`/dev/nvme1n1`)

### File read on instance-2

![testfile.txt on instance-2](Images/06-ebs-second-instance.png)

---

## Part 2.3 — Amazon EFS

### File system and mount targets

![clab-efs and its mount targets](Images/07-efs-file-system-1.png)
![clab-efs and its mount targets](Images/07-efs-file-system-2.png)

### File created on instance-1

![Writing the file on instance-1](Images/08-efs-write.png)

### File listed on instance-3

![Reading the file on instance-3](Images/09-efs-read.png)

---

## Questions

1. After you turned on static website hosting, the endpoint first answered **403 Forbidden**. Why, and what changed after you added the bucket policy?
   - By default, S3 buckets block all public access, so unauthenticated requests are denied. Adding the bucket policy granted public permission to everyone, allowing browsers to read and load the website files.

2. `testfile.txt` was still there after you moved **Backup Volume** to `instance-2`. What would have happened to a file saved on `instance-1`'s **root** volume after terminating `instance-1`?
   - It would have been deleted because an EC2 root EBS volume has `Delete on termination` enabled by default, so terminating `instance-1` deletes the root volume and all data on it.

3. Why did you run `mkfs` on `instance-1` but not on `instance-2`?
   - `mkfs` creates a new filesystem on an unformatted volume. Running it again on `instance-2` would reformat the volume and erase `testfile.txt`.

4. Why could `instance-1` and `instance-3` use the EFS file system at the same time, when an EBS volume had to be detached first? Why did they have to be in the subnets of the mount targets?
   - **Concurrent use:** EFS is a shared network file system (NFS) designed to be mounted by multiple instances simultaneously, whereas standard EBS volumes are block storage that attach to one instance at a time.
   - **Mount target subnets:** EFS mount targets provide the network endpoints (IP addresses) inside those subnets, so instances need to be in subnets with a mount target (or able to reach it) to mount the file system.

5. For each need, choose S3, EBS or EFS and give one reason: (a) a website's images, (b) the disk of a database server, (c) a folder shared by several web servers.
   - **(a) Website's images — Amazon S3:** Object storage that serves static files directly over HTTP/HTTPS with high durability and scalability.
   - **(b) Disk of a database server — Amazon EBS:** Low-latency, high-performance block storage attached directly to a single EC2 instance.
   - **(c) Folder shared by several web servers — Amazon EFS:** Managed shared file system (NFS) that allows multiple EC2 instances to read and write to the same files concurrently.

## Problems and how I solved them (optional)

- **Incomplete download due to insufficient storage:** Increased the EBS volume size from 8GB to 20GB.
- **Errors and warnings when downloading and installing the Amazon EFS client:** Cleared the existing data and redownloaded the client.

## AI note (optional)
- Suggest change EBS volume size from 8GB to 20GB.
- Provide command for clearing data in EFS and mount it again.

## Clean up

- [x] Instances `instance-1`, `instance-2`, `instance-3` terminated.
- [x] `clab-efs` and **Backup Volume** deleted.
- [x] Security groups `efs-sg` and `ec2instances-sg` deleted.
- [x] S3 bucket emptied and deleted.
