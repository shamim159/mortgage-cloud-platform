# mortgage-cloud-platform

A cloud-native platform for mortgage workflows, built on AWS as a hands-on learning project. It applies my six years of banking and mortgage experience to real cloud architecture, with each AWS lab feeding a component of the platform.

All data in this project is synthetic.

**Status:** Week 1 - IAM setup, S3 basics, AWS CLI configured

## What I built this week

- **Secured the AWS account:** enabled MFA on the root user, set up a billing budget alert, and created an IAM admin user with MFA for day-to-day work so the root user is never used for normal tasks.
- **Configured the AWS CLI** using the IAM admin user's credentials (not root).
- **Created my first S3 bucket** in the console, then recreated it with the CLI to see how console actions map to CLI commands.
- **Studied IAM and S3 access control:** users, groups, roles and policies, and how S3 bucket policies differ from IAM policies.
- **Set up this repo** and drew the first architecture diagram.

## Architecture (v0)



A first sketch of the platform: Frontend, API, Compute, Database. No specific AWS services yet. It will be refined once I've covered VPC networking and EC2 in Week 2. (please see image file)

## Dataset

A synthetic mortgage applicant dataset (clearly fictional people, generated with Python and Faker) will live in `data/`. Schema and details will be documented in `DATA.md` once it's complete.

## What I learned

- **IAM users vs roles:** users have long-term credentials, while roles give temporary access. This is why services like EC2 and Lambda should use roles instead of stored access keys.
- **Why root is locked away:** the root user can do everything and can't be restricted, so it gets MFA and stays out of daily use.
- **Identity-based vs resource-based policies:** IAM policies attach to who is acting, and S3 bucket policies attach to the bucket itself.
- **Console vs CLI:** every console action maps to an API call, which is the foundation for infrastructure as code later in the project.

## Next up

Week 2: VPC, subnets and EC2, plus Linux basics on the instance.