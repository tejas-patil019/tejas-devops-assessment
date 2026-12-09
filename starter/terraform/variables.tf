variable "vpc_id" {
  type        = string
  description = "VPC that the service runs in"
}

variable "alb_security_group_id" {
  type        = string
  description = "Security group of the load balancer in front of the service"
}
