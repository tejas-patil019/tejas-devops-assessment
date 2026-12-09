output "repository_url" {
  value = aws_ecr_repository.docscan.url
}

output "task_role_arn" {
  
  value = aws_iam_role.task.arn
}
