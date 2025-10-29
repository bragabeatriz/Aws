#!/bin/bash
yum update -y
yum install -y httpd
systemctl enable httpd
systemctl start httpd
echo "<html><h1>EC2 Lab Automatizado</h1></html>" > /var/www/html/index.html
chown -R apache:apache /var/www/html
