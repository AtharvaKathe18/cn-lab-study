# LAB ASSIGNMENT NO. 9 — APPLICATION LOAD BALANCER AND CLOUD WEBSITE
# Problem Statement:
# Create application Load Balancer and Launch website on Cloud.
#
# USER DATA SCRIPT — WEB-SERVER-1:
#!/bin/bash
dnf install -y httpd
systemctl enable --now httpd
echo "<h1>Welcome to Cloud Computing</h1><p>Response from Web Server 1</p>" > /var/www/html/index.html
#
# USER DATA SCRIPT — WEB-SERVER-2:
# Use the same script above but change "Web Server 1" to "Web Server 2".
#
# PROCEDURE:
# 1. Launch two Amazon Linux EC2 instances named Web-Server-1 and Web-Server-2
#    in the same VPC.
# 2. Allow inbound HTTP port 80 to the web-server security group from the
#    load balancer's security group.
# 3. Paste the appropriate user-data script into Advanced details -> User data.
# 4. Open EC2 -> Target Groups -> Create target group.
# 5. Choose Instances, name it CCA-Web-TG, protocol HTTP, port 80 and same VPC.
#    Set the health-check path to /.
# 6. Register both web server instances.
# 7. Open EC2 -> Load Balancers -> Create load balancer -> Application
#    Load Balancer. Name it CCA-Web-ALB and choose Internet-facing, IPv4.
# 8. Select the same VPC and subnets in at least two Availability Zones.
#    Allow inbound HTTP port 80 in the ALB security group.
# 9. Add an HTTP listener on port 80 and forward traffic to CCA-Web-TG.
# 10. Wait until both registered targets show Healthy.
# 11. Copy the ALB DNS name and open it in a browser using http://
#
# KEY CONCEPTS:
# Application Load Balancer, EC2, target group, listener, health check and DNS.
