---
title: 'phpmyadmin-unauth-access: PhpMyAdmin - Unauthenticated Access'
cve: ''
severity: 高危
type: ''
vendor: phpmyadmin
product: PhpMyAdmin
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/phpmyadmin-unauth.yaml
biupoc_url: https://poc.biu.life/ti/NQKAdBhYqHAC1uYMRrbU3dHEjXjJOaENSb3ucMTpsqoD5HkxQa0c6iJPxhv41ttW_H1VGXN0xSNMwInGVemtq9Re0iYxuGfxfjaHcg
references:
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/vulnerabilities/phpmyadmin-unauth.yaml
- https://www.youtube.com/watch?v=7K0sRavyBWE
- https://docs.escape.tech/documentation/reference/vulnerabilities/phpmyadmin_unauth_access/
- https://www.invicti.com/web-application-vulnerabilities/unprotected-phpmyadmin-interface
- https://www.acunetix.com/vulnerabilities/web/unprotected-phpmyadmin-interface/
- https://medium.com/@youssefhussein212103168/critical-phpmyadmin-authentication-bypass-via-shodan-dorking-9bf664d053f7
- https://medium.com/@souleimangeudi/phpmyadmin-4-8-0-4-8-1-authenticated-remote-code-execution-cve-2018-12613-239688d710e4
- https://www.exploit-db.com/exploits/50457
- https://www.reddit.com/r/bugbounty/comments/1sgk4k4/i_was_able_to_access_the_phpmyadmin_setup_page/
- https://pentest-tools.com/vulnerabilities-exploits/phpmyadmin-482-local-file-inclusion_2881
---

# phpmyadmin-unauth-access: PhpMyAdmin - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NQKAdBhYqHAC1uYMRrbU3dHEjXjJOaENSb3ucMTpsqoD5HkxQa0c6iJPxhv41ttW_H1VGXN0xSNMwInGVemtq9Re0iYxuGfxfjaHcg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：PhpMyAdmin
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Unauthenticated Access to phpmyadmin dashboard.

## PoC

```yaml
id: phpmyadmin-unauth-access

info:
  name: PhpMyAdmin - Unauthenticated Access
  author: pwnhxl
  severity: high
  description: Unauthenticated Access to phpmyadmin dashboard.
  reference:
    - https://www.phpmyadmin.net
  classification:
    cpe: cpe:2.3:a:phpmyadmin:phpmyadmin:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 6
    vendor: phpmyadmin
    product: phpmyadmin
    shodan-query: html:"server_databases.php"
    fofa-query: body="server_databases.php"
  tags: misconfig,phpmyadmin,unauth,vuln

http:
  - raw:
      - |
        GET {{path}} HTTP/1.1
        Host: {{Hostname}}

    payloads:
      path:
        - "/index.php"
        - "/pma/index.php"
        - "/pmd/index.php"
        - "/phpMyAdmin/index.php"
        - "/phpmyadmin/index.php"
        - "/_phpmyadmin/index.php"

    attack: batteringram
    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'server_sql.php'
          - 'server_status.php'
          - 'server_variables.php'
          - 'server_databases.php'
        condition: and

      - type: word
        part: header
        words:
          - 'Set-Cookie: phpMyAdmin='

      - type: word
        part: header
        words:
          - 'text/html'

      - type: status
        status:
          - 200
# digest: 4a0a0047304502207e9fa10d7b23b476b2d1578163bb90654bf723606fd5bcda5e09b5ddc1e8f75202210090a4cc7315329a8928681152f31a3767139315bdfaf4d7ef8ae4c5f5dbbe0b51:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_phpmyadmin-unauth-access-phpmyadmin-unauthenticated-access.yaml`](../../pocs/2025/2025_phpmyadmin-unauth-access-phpmyadmin-unauthenticated-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/phpmyadmin-unauth.yaml
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/vulnerabilities/phpmyadmin-unauth.yaml
- https://www.youtube.com/watch?v=7K0sRavyBWE
- https://docs.escape.tech/documentation/reference/vulnerabilities/phpmyadmin_unauth_access/
- https://www.invicti.com/web-application-vulnerabilities/unprotected-phpmyadmin-interface
- https://www.acunetix.com/vulnerabilities/web/unprotected-phpmyadmin-interface/
- https://medium.com/@youssefhussein212103168/critical-phpmyadmin-authentication-bypass-via-shodan-dorking-9bf664d053f7
- https://medium.com/@souleimangeudi/phpmyadmin-4-8-0-4-8-1-authenticated-remote-code-execution-cve-2018-12613-239688d710e4
- https://www.exploit-db.com/exploits/50457
- https://www.reddit.com/r/bugbounty/comments/1sgk4k4/i_was_able_to_access_the_phpmyadmin_setup_page/
- https://pentest-tools.com/vulnerabilities-exploits/phpmyadmin-482-local-file-inclusion_2881
