# Linux Service Failure

## Symptoms
A Linux service fails to start, stops unexpectedly, or shows a failed state in systemd.

## Common Causes
The service configuration file may contain an error. The application may be missing an environment variable, dependency, or required file path. The service may not have permission to access a file or port. Another process may already be using the required port.

## Useful Commands
systemctl status app
journalctl -u app -n 100
systemctl restart app
systemctl daemon-reload
ss -lntp
ps aux | grep app
ls -lah /etc/systemd/system