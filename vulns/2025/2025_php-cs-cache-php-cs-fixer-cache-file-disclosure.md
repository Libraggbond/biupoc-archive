---
title: 'php-cs-cache: PHP-CS-Fixer Cache - File Disclosure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: php cs cache
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/php-cs-cache.yaml
biupoc_url: https://poc.biu.life/ti/fcp2ar5MYn7xZ3ywrsY3-rvUPD4EOrJrf152-auBlvSfUXWNVHFjXBSP_MSd7gpQK2_aGnDDDNxr6DXHPSJiQjeXDYO-cjXd
references:
- https://www.acunetix.com/vulnerabilities/web/php-cs-fixer-cache-file-publicly-accessible-php_cs-cache/
- https://www.scribd.com/document/750003702/nykaa
---

# php-cs-cache: PHP-CS-Fixer Cache - File Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fcp2ar5MYn7xZ3ywrsY3-rvUPD4EOrJrf152-auBlvSfUXWNVHFjXBSP_MSd7gpQK2_aGnDDDNxr6DXHPSJiQjeXDYO-cjXd) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：php cs cache
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

PHP CS fixer cache internal file is disclosed.

## PoC

```yaml
id: php-cs-cache

info:
  name: PHP-CS-Fixer Cache - File Disclosure
  author: DhiyaneshDk
  severity: medium
  description: PHP CS fixer cache internal file is disclosed.
  reference:
    - https://www.acunetix.com/vulnerabilities/web/php-cs-fixer-cache-file-publicly-accessible-php_cs-cache/
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"php_cs.cache"
  tags: exposure,files,php,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.php_cs.cache"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '{"php":'
          - '"version":'
          - '"indent":'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100a29471871e13f9a145e0723f253cd8f7345f2ae8de9c4c2afa2c3cff06254dcd0220276cc3431bdc27c8acc720dd77dd8900b2547674f9d1f6d89e206683d9e09e2a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_php-cs-cache-php-cs-fixer-cache-file-disclosure.yaml`](../../pocs/2025/2025_php-cs-cache-php-cs-fixer-cache-file-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/php-cs-cache.yaml
- https://www.acunetix.com/vulnerabilities/web/php-cs-fixer-cache-file-publicly-accessible-php_cs-cache/
- https://www.scribd.com/document/750003702/nykaa
