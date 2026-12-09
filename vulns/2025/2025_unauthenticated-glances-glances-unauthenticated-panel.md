---
title: 'unauthenticated-glances: Glances Unauthenticated Panel'
cve: ''
severity: 低危
type: ''
vendor: nicolargo
product: Glances
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauthenticated-glances.yaml
biupoc_url: https://poc.biu.life/ti/gtivt6uAIdwC5jD0vhcQBnS5mPhZ5cNno5jJ_0lewFD1QusIkWYVI2BBzFhRjTeL-ctyLiCxfgv-xkILLUQ
references:
- https://github.com/nicolargo/glances/security/advisories/GHSA-wvxv-4j8q-4wjq
- https://github.com/advisories/GHSA-gh4x-f7cq-wwx6
- https://github.com/nicolargo/glances/security/advisories/GHSA-gfc2-9qmw-w7vh
- https://advisories.gitlab.com/pkg/pypi/glances/CVE-2026-30928/
- https://advisory.eventussecurity.com/advisory/glances-exposes-unauthenticated-configuration-secrets/
- https://zero.redgem.net/?p=48148
- https://www.apb.cx/exposing-system-process-monitors-to-the-web-and-why-its-a-bad-idea
- https://glances.readthedocs.io/en/latest/
- https://advisories.gitlab.com/pypi/glances/CVE-2026-32596/
---

# unauthenticated-glances: Glances Unauthenticated Panel

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gtivt6uAIdwC5jD0vhcQBnS5mPhZ5cNno5jJ_0lewFD1QusIkWYVI2BBzFhRjTeL-ctyLiCxfgv-xkILLUQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Glances
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Glance running web server mode & Unauthenticated leads system monitoring to info disclosure

## PoC

```yaml
id: unauthenticated-glances

info:
  name: Glances Unauthenticated Panel
  author: remonsec
  severity: low
  description: Glance running web server mode & Unauthenticated leads system monitoring to info disclosure
  reference:
    - https://glances.readthedocs.io/en/latest/quickstart.html#how-to-protect-your-server-or-web-server-with-a-login-password
  metadata:
    max-request: 1
  tags: exposure,glances,misconfig,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: status
        status:
          - 200

      - type: word
        part: body
        words:
          - "<title>Monitor</title>"
# digest: 4b0a00483046022100dfcf1a3b1cf0194885a44797875fa000f410044443442dc966955264e8a9723c022100bf3f1234ced62760f208e0fa7867607adfb9a8693fbce15454cefa4190efa093:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauthenticated-glances-glances-unauthenticated-panel.yaml`](../../pocs/2025/2025_unauthenticated-glances-glances-unauthenticated-panel.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauthenticated-glances.yaml
- https://github.com/nicolargo/glances/security/advisories/GHSA-wvxv-4j8q-4wjq
- https://github.com/advisories/GHSA-gh4x-f7cq-wwx6
- https://github.com/nicolargo/glances/security/advisories/GHSA-gfc2-9qmw-w7vh
- https://advisories.gitlab.com/pkg/pypi/glances/CVE-2026-30928/
- https://advisory.eventussecurity.com/advisory/glances-exposes-unauthenticated-configuration-secrets/
- https://zero.redgem.net/?p=48148
- https://www.apb.cx/exposing-system-process-monitors-to-the-web-and-why-its-a-bad-idea
- https://glances.readthedocs.io/en/latest/
- https://advisories.gitlab.com/pypi/glances/CVE-2026-32596/
