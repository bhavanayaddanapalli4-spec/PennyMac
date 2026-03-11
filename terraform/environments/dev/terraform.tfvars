region              = "us-west-2"
environment         = "dev"

vpc_cidr            = "10.42.0.0/16"

public_subnet_cidr  = "10.42.1.0/24"
private_subnet_cidr = "10.42.2.0/24"

age_days            = 180                 # keep snapshots for 6 months in dev

cron_schedule       = "cron(0 6 * * ? *)" # run daily at 6 AM UTC

memory_size         = 256                 
timeout             = 45                  