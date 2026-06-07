# TLS Certificate Troubleshooting

## Symptoms
Users may report browser warnings, failed HTTPS connections, or application errors after a certificate renewal.

## Common Causes
The certificate may not include the correct Subject Alternative Name. The server may still be using the old certificate. The private key may not match the certificate. Intermediate certificates may be missing.

## Useful Commands
openssl x509 -in cert.pem -noout -text
openssl s_client -connect example.com:443 -showcerts
systemctl restart nginx