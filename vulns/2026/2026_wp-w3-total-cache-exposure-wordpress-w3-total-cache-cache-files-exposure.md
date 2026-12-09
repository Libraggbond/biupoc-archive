---
title: 'wp-w3-total-cache-exposure: WordPress W3 Total Cache - Cache Files Exposure'
cve: ''
severity: 高危
type: ''
vendor: boldgrid
product: WordPress W3 Total Cache
published: '2026-01-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/wp-w3-total-cache-exposure.yaml
biupoc_url: https://poc.biu.life/ti/GXT5Uw3CQyBgQiGo2xXkFBUt1gGJSBcXrn9V0vG6vZQw3YBVkJvlYRNnYhh6-GaWFU6F5LQecaFaLQ9os1Tww1KXVrXsaQN2m2ULvc0u_M-U1iqk
references:
- https://pentest-tools.com/vulnerabilities-exploits/wordpress-w3-total-cache-cache-files-exposure_28399
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/wp-w3-total-cache-exposure.yaml
---

# wp-w3-total-cache-exposure: WordPress W3 Total Cache - Cache Files Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GXT5Uw3CQyBgQiGo2xXkFBUt1gGJSBcXrn9V0vG6vZQw3YBVkJvlYRNnYhh6-GaWFU6F5LQecaFaLQ9os1Tww1KXVrXsaQN2m2ULvc0u_M-U1iqk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：WordPress W3 Total Cache
- **收录日期**：2026-01-08
- **PoC 状态**：Public

## 描述

Detects publicly accessible W3 Total Cache database cache files in the wp-content/w3tc/dbcache/ directory. When database caching to disk is enabled, these files contain raw SQL query results, potentially exposing sensitive data such as user details, password hashes, emails, or other database content if the directory is not properly protected.

## PoC

```yaml
id: wp-w3-total-cache-exposure

info:
  name: WordPress W3 Total Cache - Cache Files Exposure
  author: pussycat0x
  severity: high
  description: |
    Detects publicly accessible W3 Total Cache database cache files in the wp-content/w3tc/dbcache/ directory. When database caching to disk is enabled, these files contain raw SQL query results, potentially exposing sensitive data such as user details, password hashes, emails, or other database content if the directory is not properly protected.
  reference:
    - https://www.acunetix.com/vulnerabilities/web/wordpress-w3-total-cache-plugin-predictable-cache-filenames/
    - https://www.openwall.com/lists/oss-security/2012/12/30/3
    - https://siteground.com/blog/w3-total-cache-vulnerability/
  metadata:
    verified: true
    max-request: 1
    fofa-query: body="/wp-content/w3tc/dbcache/"
  tags: wordpress,wp-plugin,w3-total-cache,exposure,cache,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/wp-content/w3tc/dbcache/"

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_all(body, "wp-content/w3tc/dbcache", "Index of","Parent Directory")'
        condition: and
# digest: 4b0a00483046022100ce3ffce20698d57c28688929a52ac63c15a05a06142669bdde8585b8e5e01f16022100c1ccf7b1c08118070be2d35cf30e18381d80e1f34c041dad2b14992a463cc2c8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_wp-w3-total-cache-exposure-wordpress-w3-total-cache-cache-files-exposure.yaml`](../../pocs/2026/2026_wp-w3-total-cache-exposure-wordpress-w3-total-cache-cache-files-exposure.yaml)


## 参考链接

- https://pentest-tools.com/vulnerabilities-exploits/wordpress-w3-total-cache-cache-files-exposure_28399
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/wp-w3-total-cache-exposure.yaml
