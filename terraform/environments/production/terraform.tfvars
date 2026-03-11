region              = "us-east-2"
environment         = "prod"

vpc_cidr            = "10.75.0.0/16"

public_subnet_cidr  = "10.75.10.0/24"
private_subnet_cidr = "10.75.20.0/24"

age_days            = 365                 # retain snapshots for 1 year

cron_schedule       = "cron(0 3 * * ? *)" # run daily at 3 AM UTC

memory_size         = 512                 # more memory for production scale
timeout             = 120                 # allow longer processing