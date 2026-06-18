# SSL Certificate Monitor

SSL/TLS certificate monitoring with expiration alerts and validation.

## Features
- Auto-discover certificates from domains
- Expiration alerts (30/14/7/1 days)
- Certificate chain validation
- OCSP stapling verification

## CLI
```bash
ssl-monitor scan --domains example.com,api.example.com
ssl-monitor watch --alert slack --threshold 30d
```

## License: MIT
