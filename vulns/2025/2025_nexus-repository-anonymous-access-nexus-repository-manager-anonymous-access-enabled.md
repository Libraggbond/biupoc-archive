---
title: 'nexus-repository-anonymous-access: Nexus Repository Manager - Anonymous Access Enabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Nexus Repository Manager
published: '2025-12-12'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/nexus-repository-anonymous-access.yaml
biupoc_url: https://poc.biu.life/ti/NjFWcojh2qj2PAkqFKLBlNyojIBrwilVM03912Q3kShQHaOEt6TxOagwA6DyRUBFsYf7-OZrL9jIh-IH0CFZozgFCxBIG3JLLImwZ2-CQwUlXlmv5jNLuUpsmg
references:
- https://help.sonatype.com/en/anonymous-access.html
- https://www.tenable.com/plugins/was/115094
- https://pentest-tools.com/vulnerabilities-exploits/nexus-repository-manager-anonymous-access-enabled_28300
- https://support.sonatype.com/hc/en-us/articles/360050779593-How-to-grant-anonymous-access-to-a-specific-repository
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/misconfiguration/nexus-repository-anonymous-access.yaml
- https://stackoverflow.com/questions/31630224/nexus-repository-browsing-without-login-or-as-without-any-security
- https://serverfault.com/questions/1129262/nexus-docker-repository-anonymous-access-to-selected-artefacts
- https://securityboulevard.com/2019/07/anonymous-access-in-nexus-repository-is-not-a-zero-day-vulnerability/
- https://www.sonatype.com/blog/anonymous-access-in-nexus-repository-manager
---

# nexus-repository-anonymous-access: Nexus Repository Manager - Anonymous Access Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NjFWcojh2qj2PAkqFKLBlNyojIBrwilVM03912Q3kShQHaOEt6TxOagwA6DyRUBFsYf7-OZrL9jIh-IH0CFZozgFCxBIG3JLLImwZ2-CQwUlXlmv5jNLuUpsmg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Nexus Repository Manager
- **收录日期**：2025-12-12
- **PoC 状态**：Public

## 描述

Detected Nexus Repository Manager instance with anonymous access enabled, allowing unauthenticated users to list and browse repositories containing private artifacts including source code, packages, and Docker images.

## PoC

```yaml
id: nexus-repository-anonymous-access

info:
  name: Nexus Repository Manager - Anonymous Access Enabled
  author: 0x_Akoko
  severity: medium
  description: |
    Detected Nexus Repository Manager instance with anonymous access enabled, allowing unauthenticated users to list and browse repositories containing private artifacts including source code, packages, and Docker images.
  reference:
    - https://help.sonatype.com/en/anonymous-access.html
    - https://help.sonatype.com/en/access-control.html
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N
    cvss-score: 6.5
    cwe-id: CWE-276
  metadata:
    max-request: 1
    verified: true
    shodan-query: title:"Nexus Repository Manager"
    fofa-query: title="Nexus Repository Manager"
  tags: misconfig,nexus,sonatype,exposure,unauth,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/service/rest/v1/repositories"

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_all(body, "\"name\"", "\"format\"", "\"type\"")'
          - 'contains_any(body, "maven", "npm", "docker", "nuget", "pypi", "raw", "apt", "yum")'
        condition: and

    extractors:
      - type: json
        part: body
        json:
          - '.[].name'
# digest: 4b0a00483046022100976daa77366809d499ed3fdc4013e7834992e9e39389b730f92dcf484d3de941022100f9a0eb63f5aed2387a34a048b4ccf7c6afa3c1b5ffb4a8be8d4ff8907845677e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_nexus-repository-anonymous-access-nexus-repository-manager-anonymous-access-enabled.yaml`](../../pocs/2025/2025_nexus-repository-anonymous-access-nexus-repository-manager-anonymous-access-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/nexus-repository-anonymous-access.yaml
- https://help.sonatype.com/en/anonymous-access.html
- https://www.tenable.com/plugins/was/115094
- https://pentest-tools.com/vulnerabilities-exploits/nexus-repository-manager-anonymous-access-enabled_28300
- https://support.sonatype.com/hc/en-us/articles/360050779593-How-to-grant-anonymous-access-to-a-specific-repository
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/misconfiguration/nexus-repository-anonymous-access.yaml
- https://stackoverflow.com/questions/31630224/nexus-repository-browsing-without-login-or-as-without-any-security
- https://serverfault.com/questions/1129262/nexus-docker-repository-anonymous-access-to-selected-artefacts
- https://securityboulevard.com/2019/07/anonymous-access-in-nexus-repository-is-not-a-zero-day-vulnerability/
- https://www.sonatype.com/blog/anonymous-access-in-nexus-repository-manager
