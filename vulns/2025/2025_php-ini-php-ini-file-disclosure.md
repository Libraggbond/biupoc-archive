---
title: 'php-ini: Php.ini File Disclosure'
cve: ''
severity: 低危
type: ''
vendor: php
product: php ini
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/php-ini.yaml
biupoc_url: https://poc.biu.life/ti/BWr7rvqWKtCprzU_TudguxGsUNxvglbwq82qlGnLKPzlNxle7zJrH2pzgOftZS2oZbObnQ4y
references:
- https://pentest-tools.com/vulnerabilities-exploits/phpini-file-disclosure_25851
- https://medium.com/@huseinabdo1974/sensitive-information-disclosure-via-publicly-accessible-user-ini-at-indrive-51b83f9a90f4
- https://borelenzo.github.io/stuff/2023/02/01/php-ini.html
- https://www.linkedin.com/pulse/dangers-exposing-phpini-wp-configphp-configuration-files-bojan-vasic
- https://www.php.net/manual/en/configuration.file.php
---

# php-ini: Php.ini File Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BWr7rvqWKtCprzU_TudguxGsUNxvglbwq82qlGnLKPzlNxle7zJrH2pzgOftZS2oZbObnQ4y) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：php ini
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

php.ini file is exposed.

## PoC

```yaml
id: php-ini

info:
  name: Php.ini File Disclosure
  author: geeknik,DhiyaneshDK
  severity: low
  description: php.ini file is exposed.
  reference:
    - https://www.php.net/manual/en/configuration.file.php
  classification:
    cpe: cpe:2.3:a:php:php:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: php
    product: php
    shodan-query: php.ini
  tags: config,exposure,files,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/php.ini"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "[PHP]"
          - "short_open_tag"
          - "safe_mode"
          - "expose_php"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100c548e4b7d53d8ef60f18bd89633589ffdb006b7d4c8a12d1b2d9f1f91df3b4f002206b29a5ac8b5c3a416f381eb8be52d679bc6aedbf93f5e88348c22dcfe56fc23f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_php-ini-php-ini-file-disclosure.yaml`](../../pocs/2025/2025_php-ini-php-ini-file-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/php-ini.yaml
- https://pentest-tools.com/vulnerabilities-exploits/phpini-file-disclosure_25851
- https://medium.com/@huseinabdo1974/sensitive-information-disclosure-via-publicly-accessible-user-ini-at-indrive-51b83f9a90f4
- https://borelenzo.github.io/stuff/2023/02/01/php-ini.html
- https://www.linkedin.com/pulse/dangers-exposing-phpini-wp-configphp-configuration-files-bojan-vasic
- https://www.php.net/manual/en/configuration.file.php
