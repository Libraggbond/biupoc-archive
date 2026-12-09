---
title: 'phpmyadmin-setup: PhpMyAdmin Setup File - Detect'
cve: ''
severity: 中危
type: ''
vendor: phpmyadmin
product: phpmyadmin
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/phpmyadmin/phpmyadmin-setup.yaml
biupoc_url: https://poc.biu.life/ti/VHKB1PyScAyTZMNsFWuzJ5x_PPc9TXx2Cd7tGZ5UJRPPJtJIeD8F9ET8GaQlx3sKuFWwuKam_myqiGfvdCZFgX6DBA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/phpmyadmin/phpmyadmin-setup.yaml
- https://github.com/0xPugal/my-nuclei-templates/blob/master/phpmyadmin-setup.yaml
- https://github.com/rix4uni/custom-nuclei-templates/blob/main/phpmyadmin-setup.yaml
- https://docs.phpmyadmin.net/en/latest/setup.html
- https://www.reddit.com/r/bugbounty/comments/1sgk4k4/i_was_able_to_access_the_phpmyadmin_setup_page/
- https://www.exploit-db.com/exploits/50457
- https://pentest-tools.com/vulnerabilities-exploits/phpmyadmin-482-local-file-inclusion_2881
- https://support.alertlogic.com/hc/en-us/articles/360002868452-Web-Server-phpMyAdmin-setup-php-Code-Injection
- https://www.phpmyadmin.net/downloads/
- https://docs.phpmyadmin.net/en/latest/config.html
---

# phpmyadmin-setup: PhpMyAdmin Setup File - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VHKB1PyScAyTZMNsFWuzJ5x_PPc9TXx2Cd7tGZ5UJRPPJtJIeD8F9ET8GaQlx3sKuFWwuKam_myqiGfvdCZFgX6DBA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：phpmyadmin
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Multiple phpMyAdmin setup files were detected.

## PoC

```yaml
id: phpmyadmin-setup

info:
  name: PhpMyAdmin Setup File - Detect
  author: sheikhrishad,thevillagehacker,Kr1shna4garwal,ArjunChandarana,0xpugal
  severity: medium
  description: Multiple phpMyAdmin setup files were detected.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
    cpe: cpe:2.3:a:phpmyadmin:phpmyadmin:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 16
    shodan-query: http.html:"phpMyAdmin"
    product: phpmyadmin
    vendor: phpmyadmin
  tags: phpmyadmin,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}{{paths}}"
    payloads:
      paths:
        - "/phpmyadmin/scripts/setup.php"
        - "/phpMyAdmin/scripts/setup.php"
        - "/_phpmyadmin/scripts/setup.php"
        - "/forum/phpmyadmin/scripts/setup.php"
        - "/php/phpmyadmin/scripts/setup.php"
        - "/typo3/phpmyadmin/scripts/setup.php"
        - "/web/phpmyadmin/scripts/setup.php"
        - "/xampp/phpmyadmin/scripts/setup.php"
        - "/sysadmin/phpMyAdmin/scripts/setup.php"
        - "/phpmyadmin/setup/index.php"
        - "/phpMyAdmin/setup/index.php"
        - "/pma/setup/index.php"
        - "/admin/pma/setup/index.php"
        - "/phpmyadmin/setup/"
        - "/setup/index.php"
        - "/admin/"
        - "/phpMyAdminOLD/setup/index.php"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "You want to configure phpMyAdmin using web interface"
          - "<title>phpMyAdmin setup</title>"
        condition: or

      - type: status
        status:
          - 200
# digest: 490a0046304402202eb8c90ba1362448e6cf255cb28f7ed363fc63ea2738f57f765accbebf672327022065da87876ecb8cdd8b9831f910faae565c9bb14a7d23024381da0637268060de:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_phpmyadmin-setup-phpmyadmin-setup-file-detect.yaml`](../../pocs/2025/2025_phpmyadmin-setup-phpmyadmin-setup-file-detect.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/phpmyadmin/phpmyadmin-setup.yaml
- https://github.com/0xPugal/my-nuclei-templates/blob/master/phpmyadmin-setup.yaml
- https://github.com/rix4uni/custom-nuclei-templates/blob/main/phpmyadmin-setup.yaml
- https://docs.phpmyadmin.net/en/latest/setup.html
- https://www.reddit.com/r/bugbounty/comments/1sgk4k4/i_was_able_to_access_the_phpmyadmin_setup_page/
- https://www.exploit-db.com/exploits/50457
- https://pentest-tools.com/vulnerabilities-exploits/phpmyadmin-482-local-file-inclusion_2881
- https://support.alertlogic.com/hc/en-us/articles/360002868452-Web-Server-phpMyAdmin-setup-php-Code-Injection
- https://www.phpmyadmin.net/downloads/
- https://docs.phpmyadmin.net/en/latest/config.html
