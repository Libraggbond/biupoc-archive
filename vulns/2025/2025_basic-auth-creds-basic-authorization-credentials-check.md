---
title: 'basic-auth-creds: Basic Authorization Credentials Check'
cve: ''
severity: 高危
type: ''
vendor: ''
product: basic-auth-creds
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/credentials.yaml
biupoc_url: https://poc.biu.life/ti/VElPMuAcZR86AhC4zpR5QzoTzvi4Dv-oWbkYpR06d2g_g4FvmKp-P0eWCsrXss2M-X3lV1UDzAtnYucQB6rX7tGgjSAc2ZeZ4_o
references:
- https://github.com/canonical/basic-auth-service
- https://www.scribd.com/document/750003702/nykaa
- https://conference.hitb.org/hitbsecconf2024bkk/materials/D1T1%20-%20Secret%20Scanning%20in%20Open%20Source%20at%20Scale%20-%20Danish%20Tariq%20&%20Hassan%20Khan%20Yusufzai.pdf
- https://en.wikipedia.org/wiki/Basic_access_authentication
- https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Authentication
- https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Authorization
- https://www.twilio.com/docs/glossary/what-is-basic-authentication
- https://mixedanalytics.com/tools/basic-authentication-generator/
- https://fastapi.tiangolo.com/advanced/security/http-basic-auth/
---

# basic-auth-creds: Basic Authorization Credentials Check

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VElPMuAcZR86AhC4zpR5QzoTzvi4Dv-oWbkYpR06d2g_g4FvmKp-P0eWCsrXss2M-X3lV1UDzAtnYucQB6rX7tGgjSAc2ZeZ4_o) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：basic-auth-creds
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Basic authorization credentials check was conducted.

## PoC

```yaml
id: basic-auth-creds

info:
  name: Basic Authorization Credentials Check
  author: gaurang
  severity: high
  description: Basic authorization credentials check was conducted.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N
    cvss-score: 7.5
    cwe-id: CWE-200
  tags: file,keys,token,auth
file:
  - extensions:
      - all

    extractors:
      - type: regex
        regex:
          - "[a-zA-Z]{3,10}://[^/\\s:@]{3,20}:[^/\\s:@]{3,20}@.{1,100}[\"'\\s]"

# Enhanced by md on 2023/05/04
# digest: 4a0a00473045022100adab349203f3598a0410c8f3c1001334e81f7234bdc2a08b635ac94e1235f58b022058d28c28d56d9c932f402b4e1b8eb2288a650b28dcdf417ca5e93efae90b402e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_basic-auth-creds-basic-authorization-credentials-check.yaml`](../../pocs/2025/2025_basic-auth-creds-basic-authorization-credentials-check.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/credentials.yaml
- https://github.com/canonical/basic-auth-service
- https://www.scribd.com/document/750003702/nykaa
- https://conference.hitb.org/hitbsecconf2024bkk/materials/D1T1%20-%20Secret%20Scanning%20in%20Open%20Source%20at%20Scale%20-%20Danish%20Tariq%20&%20Hassan%20Khan%20Yusufzai.pdf
- https://en.wikipedia.org/wiki/Basic_access_authentication
- https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Authentication
- https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Authorization
- https://www.twilio.com/docs/glossary/what-is-basic-authentication
- https://mixedanalytics.com/tools/basic-authentication-generator/
- https://fastapi.tiangolo.com/advanced/security/http-basic-auth/
