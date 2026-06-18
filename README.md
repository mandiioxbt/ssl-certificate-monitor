# Ssl Certificate Monitor

SSL/TL certificate monitoring with expiration alerts.

## Features
- Auto-discovery of certificates
- Expiration alerting (30/14/7/1 days)
- Certificate chain validation
- OCSP stapling check

## CLI
```bash
ssl-monitor scan --domains example.com,api.example.com
ssl-monitor watch --alert slack --threshold 30d
```

## License
MIT
