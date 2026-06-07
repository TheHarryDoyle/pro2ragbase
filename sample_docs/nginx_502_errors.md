# Nginx 502 Upstream Errors

## Symptoms
A web application returns HTTP 502 Bad Gateway through nginx.

## Common Causes
The upstream application may be down. Nginx may not be able to connect to the upstream port. TLS settings between nginx and the upstream service may be wrong after a certificate renewal.

## Useful Commands
systemctl status nginx
systemctl status app
journalctl -u nginx -n 100
curl -vk https://localhost