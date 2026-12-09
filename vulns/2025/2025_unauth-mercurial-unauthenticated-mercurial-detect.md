---
title: 'unauth-mercurial: Unauthenticated Mercurial Detect'
cve: ''
severity: 高危
type: ''
vendor: mercurial
product: Mercurial
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-mercurial.yaml
biupoc_url: https://poc.biu.life/ti/Yhc60wuOeo-tFxW6cGiCHSo9YFgSIktor_CAlm9Z_1S7C45P3LaPFtTxjSIl6KT0F-OfNeBMiG1iyMMVvZgfPA
references:
- https://s4e.io/tools/unauthenticated-mercurial-detect-security-misconfiguration-scanner
- https://www.scribd.com/document/750003702/nykaa
- https://beaglesecurity.com/blog/vulnerability/website-contains-ercurial-metadata-directory.html
- https://www.acunetix.com/vulnerabilities/web/mercurial-repository-found/
---

# unauth-mercurial: Unauthenticated Mercurial Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Yhc60wuOeo-tFxW6cGiCHSo9YFgSIktor_CAlm9Z_1S7C45P3LaPFtTxjSIl6KT0F-OfNeBMiG1iyMMVvZgfPA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Mercurial
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Mercurial repositories index is disclosed.

## PoC

```yaml
id: unauth-mercurial

info:
  name: Unauthenticated Mercurial Detect
  author: pussycat0x
  severity: high
  description: Mercurial repositories index is disclosed.
  classification:
    cpe: cpe:2.3:a:mercurial:mercurial:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: mercurial
    product: mercurial
    shodan-query: html:"Mercurial repositories index"
  tags: misconfig,unauth,mercurial,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Mercurial Repositories"
          - "Last modified"
        condition: and

      - type: status
        status:
          - 200
# digest: 490a0046304402205fd926b334836e80e1137ec6eee009ab32477adf493c6c48debb68e698f572ab022069f3c8771e5e92b327d5099ea767601034d2b291a411469578597805eff32ca8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauth-mercurial-unauthenticated-mercurial-detect.yaml`](../../pocs/2025/2025_unauth-mercurial-unauthenticated-mercurial-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-mercurial.yaml
- https://s4e.io/tools/unauthenticated-mercurial-detect-security-misconfiguration-scanner
- https://www.scribd.com/document/750003702/nykaa
- https://beaglesecurity.com/blog/vulnerability/website-contains-ercurial-metadata-directory.html
- https://www.acunetix.com/vulnerabilities/web/mercurial-repository-found/
