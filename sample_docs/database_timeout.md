# Database Timeout Issues

## Symptoms
An application returns database timeout errors or takes too long to respond when querying data.

## Common Causes
The database service may be down or overloaded. The application may have an incorrect database hostname, port, username, or password. Network connectivity between the application and database may be failing. Slow queries or missing indexes can also cause timeout errors.

## Useful Commands
systemctl status postgresql
systemctl status mysql
journalctl -u postgresql -n 100
journalctl -u mysql -n 100
ss -lntp
ping database-server
curl -v http://localhost:8000/health