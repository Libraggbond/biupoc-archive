---
title: 'teamcity-registration-enabled: JetBrains TeamCity - Registration Enabled'
cve: ''
severity: 高危
type: ''
vendor: jetbrains
product: JetBrains TeamCity
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/teamcity/teamcity-registration-enabled.yaml
biupoc_url: https://poc.biu.life/ti/tC_J7lXIPsYQlt_PX6VV2IgWEB8_ExUpPhHH_xg1-iJYIIohX_KV1FkS2S5d0F10Y7pAAAGMPvbUtT-EQenqBaOWTN-vJazFcR2Zq56zJh7R
references:
- https://www.tenable.com/plugins/pipeline/issues/184921
- https://www.tenable.com/plugins/was/release-notes/202601150854
- https://www.tenable.com/plugins/was/release-notes
- https://www.scribd.com/document/750003702/nykaa
- https://de.tenable.com/plugins/newest?type=was&page=3
---

# teamcity-registration-enabled: JetBrains TeamCity - Registration Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tC_J7lXIPsYQlt_PX6VV2IgWEB8_ExUpPhHH_xg1-iJYIIohX_KV1FkS2S5d0F10Y7pAAAGMPvbUtT-EQenqBaOWTN-vJazFcR2Zq56zJh7R) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：JetBrains TeamCity
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

JetBrains TeamCity allows all visitors to register due to a misconfiguration.

## PoC

```yaml
id: teamcity-registration-enabled

info:
  name: JetBrains TeamCity - Registration Enabled
  author: Ph33r
  severity: high
  description: |
    JetBrains TeamCity allows all visitors to register due to a misconfiguration.
  reference:
    - https://ph33r.medium.com/misconfig-in-teamcity-panel-lead-to-auth-bypass-in-apache-org-0day-146f6a1a4e2b
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 7.3
    cwe-id: CWE-200
    cpe: cpe:2.3:a:jetbrains:teamcity:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.component:"TeamCity"
    product: teamcity
    vendor: jetbrains
  tags: misconfig,auth-bypass,teamcity,jetbrains,intrusive,vuln

http:
  - raw:
      - |
        GET /registerUser.html?init=1 HTTP/1.1
        Host: {{Hostname}}

    host-redirects: true
    max-redirects: 2
    matchers:
      - type: word
        words:
          - '<title>Register a New User Account ? TeamCity</title>'
# digest: 4a0a00473045022100faf78d897fc0ebda9a38d0a67245c6740663acf3718731f82887f5c2357424d602200e5a0e70c378ad38fd0f6725fae325827447a4deb7191689dafaf3e84234a883:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_teamcity-registration-enabled-jetbrains-teamcity-registration-enabled.yaml`](../../pocs/2025/2025_teamcity-registration-enabled-jetbrains-teamcity-registration-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/teamcity/teamcity-registration-enabled.yaml
- https://www.tenable.com/plugins/pipeline/issues/184921
- https://www.tenable.com/plugins/was/release-notes/202601150854
- https://www.tenable.com/plugins/was/release-notes
- https://www.scribd.com/document/750003702/nykaa
- https://de.tenable.com/plugins/newest?type=was&page=3
