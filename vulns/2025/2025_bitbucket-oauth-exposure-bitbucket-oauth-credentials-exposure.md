---
title: 'bitbucket-oauth-exposure: Bitbucket OAuth Credentials Exposure'
cve: ''
severity: 高危
type: ''
vendor: atlassian
product: Bitbucket OAuth
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/bitbucket-oauth-exposure.yaml
biupoc_url: https://poc.biu.life/ti/B9zg-c4J6a7FKcr56p78LDgs0VIfGRWo9mXdffXsSeraLgMQP3Nv4BLDP2X4oKK_hia4w_0REbDqU3wED4G9OYphITrRUStdDw
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/bitbucket-oauth-exposure.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://cve.imfht.com/poc_detail/899572bf093b5a670d9c8d3f98ea24aeba70ca7e
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.9
---

# bitbucket-oauth-exposure: Bitbucket OAuth Credentials Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/B9zg-c4J6a7FKcr56p78LDgs0VIfGRWo9mXdffXsSeraLgMQP3Nv4BLDP2X4oKK_hia4w_0REbDqU3wED4G9OYphITrRUStdDw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Bitbucket OAuth
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects exposed auth.json files containing Bitbucket OAuth credentials

## PoC

```yaml
id: bitbucket-oauth-exposure

info:
  name: Bitbucket OAuth Credentials Exposure
  author: TheZakMan
  severity: high
  description: Detects exposed auth.json files containing Bitbucket OAuth credentials
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N
    cvss-score: 7.5
    cwe-id: CWE-200
  tags: exposure,bitbucket,oauth,credentials,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/{{candidate_path}}"

    threads: 10
    payloads:
      candidate_path:
        - "auth.json"
        - ".auth.json"
        - "config/auth.json"
        - "configs/auth.json"
        - "configuration/auth.json"
        - "api/auth.json"
        - "app/auth.json"
        - "assets/auth.json"
        - "data/auth.json"
        - "files/auth.json"
        - "public/auth.json"
        - "static/auth.json"
        - "uploads/auth.json"
        - "backup/auth.json"
        - "backups/auth.json"
        - "tmp/auth.json"
        - "temp/auth.json"
        - "cache/auth.json"
        - "logs/auth.json"
        - "admin/auth.json"
        - "administrator/auth.json"
        - "src/auth.json"
        - "source/auth.json"
        - "www/auth.json"
        - "web/auth.json"
        - "site/auth.json"
        - "sites/auth.json"
        - "private/auth.json"
        - "secure/auth.json"
        - "secret/auth.json"
        - "secrets/auth.json"
        - "env/auth.json"
        - "environment/auth.json"
        - "test/auth.json"
        - "tests/auth.json"
        - "dev/auth.json"
        - "development/auth.json"
        - "staging/auth.json"
        - "prod/auth.json"
        - "production/auth.json"
        - "includes/auth.json"
        - "include/auth.json"
        - "lib/auth.json"
        - "libs/auth.json"
        - "library/auth.json"
        - "vendor/auth.json"
        - "vendors/auth.json"
        - "node_modules/auth.json"
        - "storage/auth.json"
        - "database/auth.json"
        - "db/auth.json"
        - "auth/auth.json"
        - "authentication/auth.json"
        - "oauth/auth.json"
        - "keys/auth.json"
        - "credentials/auth.json"
        - "creds/auth.json"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "bitbucket-oauth"
          - "bitbucket"
        condition: or
        case-insensitive: true

      - type: regex
        regex:
          - "(?i)consumer[-_]*secret"
          - "(?i)consumer[-_]*key"

      - type: status
        status:
          - 200

    extractors:
      - type: regex
        name: bitbucket_credentials
        group: 1
        regex:
          - '"consumer-key":\s*"([^"]+)"'
          - '"consumer-secret":\s*"([^"]+)"'
          - '"consumer_key":\s*"([^"]+)"'
          - '"consumer_secret":\s*"([^"]+)"'

      - type: regex
        name: bitbucket_oauth_block
        regex:
          - '"bitbucket-oauth":\s*\{[^}]+\}'
          - '"bitbucket":\s*\{[^}]+\}'
# digest: 4a0a00473045022100a65891e26fe81d754ee21cf3527c37112a574c4b10a615850df10e78f973581402204c69790bb7d1008df6e971a9e04c291c6f4b0a7d6825828ecc13f6f1cfae34c8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_bitbucket-oauth-exposure-bitbucket-oauth-credentials-exposure.yaml`](../../pocs/2025/2025_bitbucket-oauth-exposure-bitbucket-oauth-credentials-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/bitbucket-oauth-exposure.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://cve.imfht.com/poc_detail/899572bf093b5a670d9c8d3f98ea24aeba70ca7e
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.9
