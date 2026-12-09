---
title: 'remotely-registration-enabled: Remotely Registration Enabled'
cve: ''
severity: 高危
type: ''
vendor: lucent-sea
product: remotely registration enabled
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/remotely-registration-enabled.yaml
biupoc_url: https://poc.biu.life/ti/3iuWBlzszmMWEWvl8a_9Xr8AuouL01QP_iNnlFau0JhBZskVU5cM0BCJIG8cS7EXF1iZg1MW9FHdIjB1zUvOGqY
references:
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/misconfiguration/remotely-registration-enabled.yaml
- https://pentest-tools.com/vulnerabilities-exploits/remotely-registration-enabled_28701
- https://changes.detectify.com/en/now-testing-for-the-following-vulnerabilities-GXYLbxmi
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://cve.imfht.com/poc_detail/6f65718d5b640d1744240c47ca6c1bf4bc55d2e0
---

# remotely-registration-enabled: Remotely Registration Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3iuWBlzszmMWEWvl8a_9Xr8AuouL01QP_iNnlFau0JhBZskVU5cM0BCJIG8cS7EXF1iZg1MW9FHdIjB1zUvOGqY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：remotely registration enabled
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

Checks if the Remotely self-hosted remote desktop and collaboration web application has its user registration endpoint enabled, potentially allowing anyone to register without invitation.

## PoC

```yaml
id: remotely-registration-enabled

info:
  name: Remotely Registration Enabled
  author: ritikchaddha
  severity: high
  description: |
    Checks if the Remotely self-hosted remote desktop and collaboration web application has its user registration endpoint enabled, potentially allowing anyone to register without invitation.
  impact: |
    Enabling open registration on Remotely instances may allow unauthorized users to register and gain access to the application, depending on configuration.
  remediation: |
    Disable open registration if not required by setting 'RequireInvitationCodeForRegistration' to true in the Remotely configuration.
  reference:
    - https://github.com/lucent-sea/Remotely
    - https://github.com/lucent-sea/Remotely/blob/master/README.md
  metadata:
    verified: true
    max-request: 2
    vendor: lucent-sea
    product: remotely
    framework: aspnetcore
    shodan-query: title:"Remotely"
  tags: remotely,registration,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/Identity/Account/Register'
      - '{{BaseURL}}/Account/Register'

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Create a new account.'
          - 'Remotely'
        condition: and

      - type: word
        part: body
        words:
          - 'Registration is disabled.'
        negative: true

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100a9bba8be012bbb70dc97d20442a24a72d2647af81bd1e33c2d71e5dc65436fc5022100b7dae7c0a95a7920a3f81187f952d57e832c67cf23365edd329d149c7a2ffa3e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_remotely-registration-enabled-remotely-registration-enabled.yaml`](../../pocs/2026/2026_remotely-registration-enabled-remotely-registration-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/remotely-registration-enabled.yaml
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/misconfiguration/remotely-registration-enabled.yaml
- https://pentest-tools.com/vulnerabilities-exploits/remotely-registration-enabled_28701
- https://changes.detectify.com/en/now-testing-for-the-following-vulnerabilities-GXYLbxmi
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://cve.imfht.com/poc_detail/6f65718d5b640d1744240c47ca6c1bf4bc55d2e0
