# Midterm Practical Exam — Variant 2 (VPC Perimeter Defense: SG & Custom NACL)

- **Student name: Im Chheangngim**
- **Student ID: e20221459**
- **Learner Lab user name: voclabs/user5619309=IM_CHHEANGNGIM**
- **Date completed: 03/12/2026**

## 1. Custom VPC, Subnets & Route Table
![VPC, subnets and route table](images/01-vpc-subnets-rt.png)

## 2. EC2 Instances & Security Groups
![web-ec2 and tester-ec2](images/02-ec2-instances-sg.png)
![web-ec2 and tester-ec2](images/02-ec2-instances-sg-web.png)

## 3. Baseline Pass (Default NACL)
![Baseline curl pass](images/03-baseline-pass.png)

## 4. Custom NACL Rules & Association
![Inbound Rule 90 DENY vs Rule 100 ALLOW, associated with public-web](images/04-custom-nacl-rules.png)

## 5. Selective Port 80 Denial (Browser & SSH Still Open)
![HTTP denied from tester, SSH & browser open](images/05-port80-denied-ssh-open.png)
![HTTP denied from tester, SSH & browser open](images/05-port80-denied-ssh-open-browser.png)

## 6. Stateless Outbound Proof & Least-Privilege Restore
![Outbound Rule 95 DENY 1024-65535 timeout](images/06-stateless-outbound-deny.png)
![Outbound Rule 95 DENY 1024-65535 timeout](images/06-stateless-outbound-deny-output.png)
![Outbound Rule 100 limited to TCP 1024-65535, curl works](images/07-least-privilege-outbound.png)
![Outbound Rule 100 limited to TCP 1024-65535, curl works](images/07-least-privilege-outbound-browser.png)

## 7. Stateful Security Group Proof
![web-sg with no outbound rules, curl still works](images/08-sg-stateful-proof.png)

## Clean-Up Confirmation
- [x] `web-ec2`, `tester-ec2`, `custom-nacl`, `web-sg`, `tester-sg`, `nacl-igw`, and `nacl-vpc` deleted.