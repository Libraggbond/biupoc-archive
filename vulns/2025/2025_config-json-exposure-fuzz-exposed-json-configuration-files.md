---
title: 'config-json-exposure-fuzz: Exposed JSON Configuration Files'
cve: ''
severity: 高危
type: ''
vendor: ''
product: config json
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/config-json-exposure-fuzz.yaml
biupoc_url: https://poc.biu.life/ti/8xmo_oyR7ucF_tHL50kgRSb8D12rFezUv7PfBf79zXhKb_yZgqZwVOtTeiFRakR3SESm4iZaeXE-dAKyIycCoJIMwPiC73fmXhKm6LY
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/config-json-exposure-fuzz.yaml
- https://docs.escape.tech/documentation/reference/vulnerabilities/config_json_exposure_fuzz/
- https://cve.imfht.com/poc_detail/754e7164b43362152721de00d58b2caac30b8204
- https://medium.com/@m.habibgpi/critical-misconfiguration-unprotected-config-json-1a867d5d89e2
- https://www.acunetix.com/vulnerabilities/web/unprotected-json-file-leaking-secrets/
- https://www.invicti.com/web-application-vulnerabilities/unprotected-json-file-leaking-secrets
- https://www.akto.io/test/config-file-exposure
- https://bishopfox.com/blog/exposures-configuration-files
---

# config-json-exposure-fuzz: Exposed JSON Configuration Files

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8xmo_oyR7ucF_tHL50kgRSb8D12rFezUv7PfBf79zXhKb_yZgqZwVOtTeiFRakR3SESm4iZaeXE-dAKyIycCoJIMwPiC73fmXhKm6LY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：config json
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects exposed JSON configuration files containing sensitive information including API keys, access tokens, AWS credentials, database configurations, base URLs, file paths, and application settings. These files often contain production configurations and credentials that should not be publicly accessible.

## PoC

```yaml
id: config-json-exposure-fuzz

info:
  name: Exposed JSON Configuration Files
  author: geeknik
  severity: critical
  description: |
    Detects exposed JSON configuration files containing sensitive information including API keys, access tokens, AWS credentials, database configurations, base URLs, file paths, and application settings. These files often contain production configurations and credentials that should not be publicly accessible.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H
    cvss-score: 10.0
    cwe-id: CWE-552
  metadata:
    max-request: 50
    github-query: filename:config.json
  tags: config,exposure,files,fuzz,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}{{path}}"

    payloads:
      path:
        # Root level configs
        - /config.json
        - /configuration.json
        - /settings.json
        - /configs.json
        - /conf.json
        - /app.config.json
        - /application.json
        # Environment specific configs
        - /config.prod.json
        - /config.production.json
        - /config.dev.json
        - /config.development.json
        - /config.staging.json
        - /config.test.json
        - /config.local.json
        # Common config paths
        - /config/config.json
        - /config/default.json
        - /config/prod.json
        - /config/production.json
        - /config/development.json
        - /config/app.json
        # Application specific paths
        - /app/config.json
        - /src/config.json
        - /assets/config.json
        - /assets/config.production.json
        - /assets/configs.json
        - /static/config.json
        - /public/config.json
        - /dist/config.json
        - /js/config.json
        # API configs
        - /api/config.json
        - /api/v1/config.json
        - /api/v2/config.json
        - /apiconfig.json
        # Framework specific
        - /angular/config.json
        - /react/config.json
        - /vue/config.json
        # Credentials & secrets
        - /credentials/config.json
        - /secrets/config.json
        - /secret/config.json
        - /keys/config.json
        - /auth/config.json
        # AWS related
        - /aws/config.json
        - /aws/credentials.json
        - /cloud/config.json
        - /s3/config.json
        # Database configs
        - /db/config.json
        - /database/config.json
        - /mysql/config.json
        - /postgres/config.json
        - /mongodb/config.json

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: header
        words:
          - "application/json"
          - "text/json"
          - "text/plain"
        condition: or

      - type: word
        part: header
        words:
          - "text/html"
          - "text/php"
        condition: or
        negative: true

      - type: status
        status:
          - 200

      - type: regex
        part: body
        regex:
          - '(?i)(\"(api_key|apikey|token|secret|password|passwd|pwd|auth|access_key|secret_key)\":\s*\"[^\"]{8,}\")'
        condition: or

    extractors:
      # Original extractors
      - type: regex
        name: api_credentials
        regex:
          - '\"(api_key|apikey|token|secret|auth)\":\s*\"([^\"]{8,})\"'
          - '\"access_token\":\s*\"([^\"]{8,})\"'
          - '\"authorization\":\s*\"([^\"]{8,})\"'

      - type: regex
        name: aws_credentials
        regex:
          - '\"aws_access_key_id\":\s*\"([^\"]{20,})\"'
          - '\"aws_secret_access_key\":\s*\"([^\"]{20,})\"'
          - '\"aws_session_token\":\s*\"([^\"]{20,})\"'

      - type: regex
        name: database_credentials
        regex:
          - '\"(db_password|database_password|mysql_password|postgresql_password|mongo_password)\":\s*\"([^\"]{8,})\"'
          - '\"(connection_string|connection_url|database_url)\":\s*\"([^\"]+)\"'

      - type: regex
        name: endpoints
        regex:
          - '\"(url|endpoint|uri|host|server)\":\s*\"(https?://[^\"]+)\"'
          - '\"(webhook|callback)\":\s*\"(https?://[^\"]+)\"'

      # New specific extractors
      - type: regex
        name: base_urls
        regex:
          - '"baseUrl":\s*"(https?://[^"]+)"'
          - '"baseURL":\s*"(https?://[^"]+)"'
          - '"fileUrl":\s*"(https?://[^"]+)"'
          - '"loginAppUrl":\s*"(https?://[^"]+)"'
          - '"aimBaseUrl":\s*"(https?://[^"]+)"'

      - type: regex
        name: access_codes
        regex:
          - '"accessCode":\s*"([A-Za-z0-9+/=]{40,})"'
          - '"recaptchaSiteKey":\s*"([A-Za-z0-9_-]{40,})"'

      - type: regex
        name: token_config
        regex:
          - '"tokenExpire":\s*(\d+)'
          - '"refreshTokenExpire":\s*(\d+)'

      - type: regex
        name: environment
        regex:
          - '"production":\s*(true|false)'

      - type: regex
        name: sensitive_endpoints
        regex:
          - 'https?://[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}/(?:login|api|admin|dashboard|auth)'
# digest: 4a0a00473045022059eed21f4e48709b04019e145565bfef2f56a85e0fd0edb8d1d16d69f28631c80221008d05d3da33d401a602575d3a5ee75c295996c760fd5fda5c848f8e08966a3f22:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_config-json-exposure-fuzz-exposed-json-configuration-files.yaml`](../../pocs/2025/2025_config-json-exposure-fuzz-exposed-json-configuration-files.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/config-json-exposure-fuzz.yaml
- https://docs.escape.tech/documentation/reference/vulnerabilities/config_json_exposure_fuzz/
- https://cve.imfht.com/poc_detail/754e7164b43362152721de00d58b2caac30b8204
- https://medium.com/@m.habibgpi/critical-misconfiguration-unprotected-config-json-1a867d5d89e2
- https://www.acunetix.com/vulnerabilities/web/unprotected-json-file-leaking-secrets/
- https://www.invicti.com/web-application-vulnerabilities/unprotected-json-file-leaking-secrets
- https://www.akto.io/test/config-file-exposure
- https://bishopfox.com/blog/exposures-configuration-files
