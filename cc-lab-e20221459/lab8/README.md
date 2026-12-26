# Cloud Lab 8 Submission — Cost Estimation

- **Student name: Im Chheangngim**
- **Student ID: e20221459**
- **Date completed: 26/12/2026**
- **Public estimate link:** https://calculator.aws/#/estimate?id=6d848aa7dfda7187736a8cd41475df9f0f92987
- **CSV export:** [estimate.csv](estimate.csv)

---

## 1. Services added

![My Estimate with three services](images/01-services-added.png)

## 2. Load balancer configuration

![Elastic Load Balancing configuration](images/02-load-balancer.png)

## 3. EC2 configuration

![EC2 configuration](images/03-ec2.png)
![EC2 configuration part 2](images/03-ec2_2.png)
![EC2 configuration part 3](images/03-ec2_3.png)

## 4. Cost summary

![Estimate summary](images/04-summary.png)

| Service | Monthly cost (USD) | 12-month cost (USD) |
|---|---:|---:|
| Elastic Load Balancing | 51.47 | 617.64 |
| Amazon EC2 | 32.19 | 386.31 |
| Amazon RDS for MySQL | 285.07 | 3,420.84 |
| **Total** | **368.73** | **4,424.76** |

## 5. CSV export

![CSV export](images/05-csv-export.png)

## 6. Shared link

![Share dialog](images/06-share-link.png)

---

## Questions

1. Which service costs the most in your estimate? Give one reason from its configuration.
   - **Amazon RDS for MySQL** costs the most ($285.07/month). It is configured with **Multi-AZ** deployment on a `db.m6g.large` instance running 100% of the month, which provisions a standby replica in a second Availability Zone and doubles the instance and storage cost.

2. Change the RDS deployment from **Multi-AZ** to **Single-AZ** (do not save it in your shared estimate). How does the RDS cost change, and what do you lose by choosing Single-AZ?
   - The RDS cost drops by roughly **half** because you only pay for a single database instance and storage instead of two. You lose **high availability and automatic failover**—if the Availability Zone or primary database fails, there is no standby replica to take over automatically, causing downtime.

3. The EC2 workload uses **Daily spike traffic** (1 instance, 2 at peak). Why is this cheaper than running 2 instances all the time?
   - You only pay for the second instance during the 8 hr 30 min peak window on weekdays (Monday–Friday) and pay for 1 baseline instance the rest of the time, rather than paying for 2 instances running 24/7.

4. Why is it useful to estimate the cost of an architecture **before** deploying it?
   - It helps forecast the budget, compare configuration trade-offs (like Multi-AZ vs. Single-AZ or instance sizing) to optimize costs, and prevent unexpected AWS bills after deployment.

## AI note (optional)
