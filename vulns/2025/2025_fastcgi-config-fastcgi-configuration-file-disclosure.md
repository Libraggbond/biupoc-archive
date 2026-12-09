---
title: 'fastcgi-config: FastCGI Configuration - File Disclosure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: fastcgi-config
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/fastcgi-config.yaml
biupoc_url: https://poc.biu.life/ti/AKJMFxk4H006ElrpL0-UQeurtfgQ0_MClfZ8tAoesZH2PPa_GJWcIsurB64X1BkBnwXbaJW4gF9HKqbKU3Q_hq41uf-V6GUaSWE
references:
- https://pentest-tools.com/vulnerabilities-exploits/fastcgi-configuration-file-disclosure_26960
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.7
- https://nealpoole.com/blog/2011/04/setting-up-php-fastcgi-and-nginx-dont-trust-the-tutorials-check-your-configuration/
- https://www.synacktiv.com/en/publications/cve-2025-23016-exploiting-the-fastcgi-library
- https://www.invicti.com/web-application-vulnerabilities/nginx-php-code-execution-via-fastcgi
- https://www.verylazytech.com/fastcgi-port-9000
- https://www.invicti.com/web-application-vulnerabilities/fastcgi-unauthorized-access-vulnerability
- https://www.acunetix.com/vulnerabilities/web/nginx-php-code-execution-via-fastcgi/
---

# fastcgi-config: FastCGI Configuration - File Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AKJMFxk4H006ElrpL0-UQeurtfgQ0_MClfZ8tAoesZH2PPa_GJWcIsurB64X1BkBnwXbaJW4gF9HKqbKU3Q_hq41uf-V6GUaSWE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：fastcgi-config
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

FastCGI configuration file is exposed and accessible, potentially leading to sensitive information disclosure.

## PoC

```yaml
id: fastcgi-config

info:
  name: FastCGI Configuration - File Disclosure
  author: DhiyaneshDk
  severity: medium
  description: |
    FastCGI configuration file is exposed and accessible, potentially leading to sensitive information disclosure.
  metadata:
    verified: true
    max-request: 2
  tags: fastcgi,config,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/fastcgi.conf"
      - "{{BaseURL}}/config/fastcgi.conf"

    stop-at-first-match: true

    matchers:
      - type: dsl
        dsl:
          - contains_all(body, 'fastcgi_param','fastcgi_script')
          - contains(content_type, 'application/octet-stream')
        condition: and
# digest: 490a0046304402205911334c5f58189624b442af283bf27c408043767351ec5a5feac4e614245294022076d78723d466236fce61b3a245eb66dd029186be5bd95d6862cbc23abd258c4c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_fastcgi-config-fastcgi-configuration-file-disclosure.yaml`](../../pocs/2025/2025_fastcgi-config-fastcgi-configuration-file-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/fastcgi-config.yaml
- https://pentest-tools.com/vulnerabilities-exploits/fastcgi-configuration-file-disclosure_26960
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.7
- https://nealpoole.com/blog/2011/04/setting-up-php-fastcgi-and-nginx-dont-trust-the-tutorials-check-your-configuration/
- https://www.synacktiv.com/en/publications/cve-2025-23016-exploiting-the-fastcgi-library
- https://www.invicti.com/web-application-vulnerabilities/nginx-php-code-execution-via-fastcgi
- https://www.verylazytech.com/fastcgi-port-9000
- https://www.invicti.com/web-application-vulnerabilities/fastcgi-unauthorized-access-vulnerability
- https://www.acunetix.com/vulnerabilities/web/nginx-php-code-execution-via-fastcgi/
