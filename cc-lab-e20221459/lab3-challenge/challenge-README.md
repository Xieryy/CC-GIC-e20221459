# Cloud Lab 3 Challenge Submission — Secure S3 Bucket

- **Student name: Im Chheangngim**
- **Student ID: e20221459**
- **Learner Lab user name: voclabs/user5619309=IM_CHHEANGNGIM**
- **Bucket name: clab-datastore-400041065288**
- **Date completed: 27/11/2026**

---

## 1. Bucket

![Bucket list](Images/01-bucket.png)

## 2. Object ownership

![Object Ownership](Images/02-object-ownership.png)

## 3. Public access policy

![Bucket policy](Images/03a-bucket-policy.png)

![Public object loaded in the browser](Images/03b-public-object.png)

![Private object denied](Images/03c-private-object.png)

My policy is in [bucket-policy.json](bucket-policy.json). Explain which line limits public access to the `public/` folder:

- `"Resource": "arn:aws:s3:::clab-datastore-400041065288/public/*"` — this restricts the `s3:GetObject` permission solely to objects inside the `public/` prefix.

## 4. Versioning

![Versioning enabled](Images/04-versioning.png)

## 5. Lifecycle rule

![Lifecycle rule](Images/05-lifecycle.png)

---

## Questions

1. You turned off parts of **Block Public Access** for this bucket. Why was that needed, and why is it still safe for the objects outside `public/`?
   - Disabling the public bucket policy blocks was required so S3 would allow a bucket policy granting public `s3:GetObject` access. Objects outside `public/` remain private because S3 denies access by default and the policy's `Resource` (`.../public/*`) only matches the `public/` prefix.

2. What is a **noncurrent version**? Give an example from your own test.
   - A **noncurrent version** is an older version of an object kept by S3 after the object is overwritten or deleted while versioning is enabled. For example, uploading a new version of `public/index.html` made the new upload the current version while the previous `index.html` became a noncurrent version.

3. Why move noncurrent versions to S3 Standard-IA instead of deleting them?
   - Transitioning noncurrent versions to **S3 Standard-IA** reduces storage costs for older files while keeping them available for fast recovery or rollback in case of accidental overwrites or deletions.

## AI note (optional)

## Clean up

- [x] All object versions deleted and the bucket deleted.
