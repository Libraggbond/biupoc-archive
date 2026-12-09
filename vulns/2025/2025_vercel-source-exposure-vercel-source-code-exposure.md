---
title: 'vercel-source-exposure: Vercel Source Code Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Vercel
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/vercel-source-exposure.yaml
biupoc_url: https://poc.biu.life/ti/cJIwiP5tH57W9Su7dIXxavbdIn-6zZsIYQKlIol6ior-52JYuoFAhc191Ok215AHynZM-Djc7M-slime04s
references:
- https://www.tenable.com/plugins/was/114278
- https://pentest-tools.com/vulnerabilities-exploits/vercel-source-code-exposure_24779
- https://vercel.com/kb/bulletin/vercel-april-2026-security-incident
- https://vercel.com/docs/projects/overview#logs-and-source-protection
- https://www.trendmicro.com/en_us/research/26/d/vercel-breach-oauth-supply-chain.html
- https://safe.security/resources/blog/vercel-breach-third-party-risk-management/
- https://github.com/OpenSourceMalware/vercel-april2026-incident-response
- https://www.ox.security/blog/vercel-context-ai-supply-chain-attack-breachforums/
- https://s4e.io/tools/vercel-configuration-disclosure-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.6.5
---

# vercel-source-exposure: Vercel Source Code Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cJIwiP5tH57W9Su7dIXxavbdIn-6zZsIYQKlIol6ior-52JYuoFAhc191Ok215AHynZM-Djc7M-slime04s) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Vercel
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The Vercel Source Code Exposure misconfiguration allows an attacker to access sensitive source code files on the Vercel platform.

## PoC

```yaml
id: vercel-source-exposure

info:
  name: Vercel Source Code Exposure
  author: hlop
  severity: medium
  description: |
    The Vercel Source Code Exposure misconfiguration allows an attacker to access sensitive source code files on the Vercel platform.
  reference:
    - https://vercel.com/docs/projects/overview#logs-and-source-protection
  metadata:
    max-request: 1
    fofa-query: cname_domain="vercel.app" || icon_hash="-2070047203"
  tags: vercel,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/_src"

    redirects: true
    max-redirects: 3

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Deployment Source</title>"
          - "Deployment Source – Dashboard – Vercel"
        condition: or

      - type: word
        part: body
        words:
          - "<title>Login – Vercel</title>"
        negative: true
# digest: 4b0a00483046022100b513f8617c79e4f1be32b8e2cd6a8bf5f90e066e14d8eba34c817b435a504aad022100c7991a51403dbb2f9eeff3e117315fdea7b1a6a2e1e49190d1764bff40c8a529:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_vercel-source-exposure-vercel-source-code-exposure.yaml`](../../pocs/2025/2025_vercel-source-exposure-vercel-source-code-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/vercel-source-exposure.yaml
- https://www.tenable.com/plugins/was/114278
- https://pentest-tools.com/vulnerabilities-exploits/vercel-source-code-exposure_24779
- https://vercel.com/kb/bulletin/vercel-april-2026-security-incident
- https://vercel.com/docs/projects/overview#logs-and-source-protection
- https://www.trendmicro.com/en_us/research/26/d/vercel-breach-oauth-supply-chain.html
- https://safe.security/resources/blog/vercel-breach-third-party-risk-management/
- https://github.com/OpenSourceMalware/vercel-april2026-incident-response
- https://www.ox.security/blog/vercel-context-ai-supply-chain-attack-breachforums/
- https://s4e.io/tools/vercel-configuration-disclosure-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.6.5
