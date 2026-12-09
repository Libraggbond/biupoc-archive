---
title: 'php-user-ini-disclosure: Php User.ini Disclosure'
cve: ''
severity: 中危
type: ''
vendor: php
product: Php
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/php-user-ini-disclosure.yaml
biupoc_url: https://poc.biu.life/ti/S4FOEOLQ865sAJEiyzQSTITw6RIgim630BZAJGr1C-GqKfD5TT-oYft-mG5sQJ3bDlwbZag6W5KtWim2eJk
references:
- https://s4e.io/tools/php-user-ini-disclosure-scanner
- https://borelenzo.github.io/stuff/2023/02/01/php-ini.html
- https://medium.com/@huseinabdo1974/sensitive-information-disclosure-via-publicly-accessible-user-ini-at-indrive-51b83f9a90f4
- https://www.php.net/manual/en/configuration.file.per-user.php
- https://github.com/geeknik/the-nuclei-templates/blob/main/php-user-ini.yaml
- https://github.com/ping-0day/templates/blob/main/php-user-ini.yaml
- https://pentest-tools.com/vulnerabilities-exploits/phpini-file-disclosure_25851
- https://www.acunetix.com/vulnerabilities/web/version-disclosure-php/
---

# php-user-ini-disclosure: Php User.ini Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/S4FOEOLQ865sAJEiyzQSTITw6RIgim630BZAJGr1C-GqKfD5TT-oYft-mG5sQJ3bDlwbZag6W5KtWim2eJk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Php
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

PHP user.ini file is exposed.

## PoC

```yaml
id: php-user-ini-disclosure

info:
  name: Php User.ini Disclosure
  author: dhiyaneshDk
  severity: medium
  description: PHP user.ini file is exposed.
  reference:
    - https://github.com/detectify/ugly-duckling/blob/master/modules/crowdsourced/php-user-ini-disclosure.json
  metadata:
    max-request: 2
  tags: exposure,config,files,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/user.ini"
      - "{{BaseURL}}/.user.ini"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "assert"
          - "highlight"
          - "opcache"
          - "mssql"
          - "oci8"
          - "agent"
        part: body
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100cfd532d40ffe425d2e32e330f183a7262f3743440fa2a9d9e7bcdac04cdf9801022070d29983da005a380a48ab1e3ae8233183a98aa1962cca24dd0975cc9cfeae91:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_php-user-ini-disclosure-php-user-ini-disclosure.yaml`](../../pocs/2025/2025_php-user-ini-disclosure-php-user-ini-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/php-user-ini-disclosure.yaml
- https://s4e.io/tools/php-user-ini-disclosure-scanner
- https://borelenzo.github.io/stuff/2023/02/01/php-ini.html
- https://medium.com/@huseinabdo1974/sensitive-information-disclosure-via-publicly-accessible-user-ini-at-indrive-51b83f9a90f4
- https://www.php.net/manual/en/configuration.file.per-user.php
- https://github.com/geeknik/the-nuclei-templates/blob/main/php-user-ini.yaml
- https://github.com/ping-0day/templates/blob/main/php-user-ini.yaml
- https://pentest-tools.com/vulnerabilities-exploits/phpini-file-disclosure_25851
- https://www.acunetix.com/vulnerabilities/web/version-disclosure-php/
