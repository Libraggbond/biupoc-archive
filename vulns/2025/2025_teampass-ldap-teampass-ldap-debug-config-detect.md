---
title: 'teampass-ldap: Teampass LDAP Debug Config - Detect'
cve: ''
severity: 中危
type: ''
vendor: teampass
product: teampass ldap
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/teampass-ldap.yaml
biupoc_url: https://poc.biu.life/ti/JUmCpXfKA1EhmEsFlOdDSrPo2c98MOvRCWtuOvnSak9Gs76ZGOlwOLLaAJmh7TkCq-mkh9uRkVDk0bAQFkv1LEnP6Q
references:
- https://s4e.io/tools/teampass-ldap-debug-config-scanner
- https://github.com/nilsteampassnet/TeamPass/issues/2713
- https://teampass.readthedocs.io/en/latest/install/ldap/
- https://github.com/nilsteampassnet/TeamPass/discussions/3842
- https://github.com/nilsteampassnet/TeamPass/issues/3297
- https://nuclei-templates.com/vulnerability/dast/
- https://teampass.userecho.com/communities/1/topics/100-more-authentication-debug-tools-and-debug-mode
---

# teampass-ldap: Teampass LDAP Debug Config - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JUmCpXfKA1EhmEsFlOdDSrPo2c98MOvRCWtuOvnSak9Gs76ZGOlwOLLaAJmh7TkCq-mkh9uRkVDk0bAQFkv1LEnP6Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：teampass ldap
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Teampass ldap.debug.txt config was detected. This file is generated on "/files/ldap.debug.txt" for versions earlier than 3.0.0.0 when utilizing the "Test current configuration" in LDAP settings.

## PoC

```yaml
id: teampass-ldap

info:
  name: Teampass LDAP Debug Config - Detect
  author: josecosta
  severity: medium
  description: |
    Teampass ldap.debug.txt config was detected. This file is generated on "/files/ldap.debug.txt" for versions earlier than 3.0.0.0 when utilizing the "Test current configuration" in LDAP settings.
  reference:
    - https://github.com/nilsteampassnet/TeamPass/commit/ea9838481a58879cdf3def31046955efcff5a546#diff-61809be6a8fff101e3748a0c7dfad90bR16
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N
    cvss-score: 7.5
    cwe-id: CWE-200
    cpe: cpe:2.3:a:teampass:teampass:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    fofa-query: app="TEAMPASS"
    product: teampass
    vendor: teampass
  tags: exposure,teampass,ldap,logs,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/files/ldap.debug.txt"

    matchers-condition: and
    matchers:
      - type: word
        part: header
        words:
          - 'base_dn'
          - 'search_base'
          - 'bind_dn'
          - 'bind_passwd'
        condition: and

      - type: word
        part: header
        words:
          - 'text/plain'

      - type: status
        status:
          - 200
# digest: 4b0a004830460221008685be24c7141a30282dbefbc52e6e66fe7d70866890251e8dec34c03fd3f91b022100f0d315a71951c53dd6908ca49845b66b4ee1e2e370c97f0fb4ccef7bc7650e9e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_teampass-ldap-teampass-ldap-debug-config-detect.yaml`](../../pocs/2025/2025_teampass-ldap-teampass-ldap-debug-config-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/teampass-ldap.yaml
- https://s4e.io/tools/teampass-ldap-debug-config-scanner
- https://github.com/nilsteampassnet/TeamPass/issues/2713
- https://teampass.readthedocs.io/en/latest/install/ldap/
- https://github.com/nilsteampassnet/TeamPass/discussions/3842
- https://github.com/nilsteampassnet/TeamPass/issues/3297
- https://nuclei-templates.com/vulnerability/dast/
- https://teampass.userecho.com/communities/1/topics/100-more-authentication-debug-tools-and-debug-mode
