---
title: 'symfony-database-config: Symfony Database Configuration File - Detect'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Symfony Database Config
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/symfony-database-config.yaml
biupoc_url: https://poc.biu.life/ti/E5sshkd5BMl5bWaa39211JRzkpKzkUqiEKOyUIsi-iIvEXybeve8AFLlVAexW7polmvon_XSz19f1kqeiG4wAvCw56w8gT6Cq1_PI-5Eh8I
references:
- https://s4e.io/tools/symfony-config-exposure-scanner
- https://beaglesecurity.com/blog/vulnerability/symfony-database-configuration-exposure.html
- https://www.acunetix.com/vulnerabilities/web/symfony-databases-yml-configuration-file/
- https://symfony.com/doc/current/configuration.html
- https://symfony.com/legacy/doc/reference/1_3/en/07-databases
- https://www.scribd.com/document/750003702/nykaa
- https://stackoverflow.com/questions/66685243/configure-a-symfony-database-connection-from-ini-file
- https://symfony.com/doc/current/doctrine.html
---

# symfony-database-config: Symfony Database Configuration File - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/E5sshkd5BMl5bWaa39211JRzkpKzkUqiEKOyUIsi-iIvEXybeve8AFLlVAexW7polmvon_XSz19f1kqeiG4wAvCw56w8gT6Cq1_PI-5Eh8I) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Symfony Database Config
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Symfony database configuration file was detected and may contain database credentials.

## PoC

```yaml
id: symfony-database-config

info:
  name: Symfony Database Configuration File - Detect
  author: pdteam,geeknik
  severity: high
  description: Symfony database configuration file was detected and may contain database credentials.
  reference:
    - https://symfony.com/legacy/doc/reference/1_3/en/07-Databases
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N
    cvss-score: 7.5
    cwe-id: CWE-200
  metadata:
    max-request: 1
  tags: config,exposure,symfony,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/config/databases.yml"

    matchers-condition: and
    matchers:
      - type: word
        part: header
        words:
          - "text/html"
        negative: true

      - type: status
        status:
          - 200

      - type: word
        words:
          - "class:"
          - "param:"
        condition: and
        part: body
# digest: 4b0a00483046022100b5fa6509a27a27610bbcf2cddab4b47abf9176623ccb87165829e0f3557c786f022100f0eb967e6b12d0de2521c9e3fe461fc9214c69032cc85e9538757db0cc33174d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_symfony-database-config-symfony-database-configuration-file-detect.yaml`](../../pocs/2025/2025_symfony-database-config-symfony-database-configuration-file-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/symfony-database-config.yaml
- https://s4e.io/tools/symfony-config-exposure-scanner
- https://beaglesecurity.com/blog/vulnerability/symfony-database-configuration-exposure.html
- https://www.acunetix.com/vulnerabilities/web/symfony-databases-yml-configuration-file/
- https://symfony.com/doc/current/configuration.html
- https://symfony.com/legacy/doc/reference/1_3/en/07-databases
- https://www.scribd.com/document/750003702/nykaa
- https://stackoverflow.com/questions/66685243/configure-a-symfony-database-connection-from-ini-file
- https://symfony.com/doc/current/doctrine.html
