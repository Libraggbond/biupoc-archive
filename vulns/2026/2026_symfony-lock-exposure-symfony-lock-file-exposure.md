---
title: 'symfony-lock-exposure: Symfony Lock File - Exposure'
cve: ''
severity: 低危
type: ''
vendor: symfony
product: Symfony Lock Exposure
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/symfony-lock-exposure.yaml
biupoc_url: https://poc.biu.life/ti/YbI9dgkJZqL0zJjGKW0-D5KfP4vxqtAje4DlrjbQFCGJIAW4tv5qAXGdDO8nE7tBD6R8Q8sSuewqz9leK-Fdrg
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/symfony-lock-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/symfony-lock-file-exposure_28662
- https://s4e.io/tools/symfony-lock-file-exposure-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates
- https://beaglesecurity.com/blog/vulnerability/symfony-database-configuration-exposure.html
---

# symfony-lock-exposure: Symfony Lock File - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YbI9dgkJZqL0zJjGKW0-D5KfP4vxqtAje4DlrjbQFCGJIAW4tv5qAXGdDO8nE7tBD6R8Q8sSuewqz9leK-Fdrg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Symfony Lock Exposure
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

symfony.lock was found accessible, exposing a full list of installed Composer packages, library versions, and metadata for a Symfony-based PHP application. Disclosure of this file can provide insight into the application's attack surface, potentially revealing vulnerable or outdated dependencies and aiding an attacker in choosing their exploit strategy.

## PoC

```yaml
id: symfony-lock-exposure

info:
  name: Symfony Lock File - Exposure
  author: ritikchaddha
  severity: low
  description: |
    symfony.lock was found accessible, exposing a full list of installed Composer packages, library versions, and metadata for a Symfony-based PHP application. Disclosure of this file can provide insight into the application's attack surface, potentially revealing vulnerable or outdated dependencies and aiding an attacker in choosing their exploit strategy.
  impact: |
    Attackers can enumerate all installed Composer packages and versions, increasing the risk of targeted attacks (e.g., against known CVEs in dependencies) or application fingerprinting.
  remediation: |
    Restrict direct access to internal and sensitive files such as symfony.lock via proper web server configuration (e.g., .htaccess, nginx directives) and consider excluding such files from the web root in deployment.
  reference:
    - https://cheatsheetseries.owasp.org/cheatsheets/Information_Leakage.html
    - https://symfony.com/doc/current/deployment.html
  metadata:
    verified: true
    max-request: 1
    vendor: symfony
    product: symfony
    shodan-query: http.component:"symfony"
    fofa-query: body="symfony.lock"
  tags: symfony,exposure,composer,php,config,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/symfony.lock"

    matchers:
      - type: dsl
        dsl:
          - 'contains_all(body, "version\":", ": {", "branch\":")'
          - 'contains_any(body, "symfony/", "php\":")'
          - 'status_code == 200'
        condition: and
# digest: 4b0a00483046022100e9d24ddcf142e55e85a6b172ad62bc6cf23efcb4afdd0c37bf77addee5741593022100fe6b0256c3dd87d04720bd40dcba44cdf109ac35cb97763d46fa25699eec0a11:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_symfony-lock-exposure-symfony-lock-file-exposure.yaml`](../../pocs/2026/2026_symfony-lock-exposure-symfony-lock-file-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/symfony-lock-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/symfony-lock-file-exposure_28662
- https://s4e.io/tools/symfony-lock-file-exposure-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates
- https://beaglesecurity.com/blog/vulnerability/symfony-database-configuration-exposure.html
