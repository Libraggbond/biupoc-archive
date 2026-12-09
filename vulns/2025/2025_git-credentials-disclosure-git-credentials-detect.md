---
title: 'git-credentials-disclosure: Git Credentials - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Git Credentials
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/git-credentials-disclosure.yaml
biupoc_url: https://poc.biu.life/ti/UrXnt07nlFOknK_d2WBQx38kgDTT2Cs_GHwnlNObrqmoEbOBRnD8dglYLIfk2QSGZV3-44AerfVEABWDBeOTwf4dtts
references:
- https://www.akto.io/test/git-credentials-disclosure
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/generic/git-credentials-disclosure.yaml
- https://www.sentinelone.com/vulnerability-database/cve-2020-5260/
- https://nsfocusglobal.com/git-credential-disclosure-vulnerability-cve-2020-5260-threat-alert/
- https://flatt.tech/research/posts/clone2leak-your-git-credentials-belong-to-us/
- https://github.blog/open-source/git/git-security-vulnerabilities-announced-5/
- https://git-scm.com/docs/git-credential-store
- https://git-scm.com/book/en/v2/Git-Tools-Credential-Storage
---

# git-credentials-disclosure: Git Credentials - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UrXnt07nlFOknK_d2WBQx38kgDTT2Cs_GHwnlNObrqmoEbOBRnD8dglYLIfk2QSGZV3-44AerfVEABWDBeOTwf4dtts) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Git Credentials
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Git credentials were detected.

## PoC

```yaml
id: git-credentials-disclosure

info:
  name: Git Credentials - Detect
  author: dhiyaneshDk
  severity: medium
  description: Git credentials were detected.
  reference:
    - https://github.com/detectify/ugly-duckling/blob/master/modules/crowdsourced/git-credentials-disclosure.json
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 1
  tags: exposure,config,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.git-credentials"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "https://"
          - "@github.com"
        condition: and

      - type: status
        status:
          - 200

      - type: word
        part: header
        words:
          - "text/html"
        negative: true
# digest: 4a0a004730450221008470408b7022d96c229841e1c5dcd8070fedebfb566ef98255fe660fe615d1dd022077c50c596b2d728a246461841ecc4ca790386706f1d88b6360388d1bbcbdc252:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_git-credentials-disclosure-git-credentials-detect.yaml`](../../pocs/2025/2025_git-credentials-disclosure-git-credentials-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/git-credentials-disclosure.yaml
- https://www.akto.io/test/git-credentials-disclosure
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/generic/git-credentials-disclosure.yaml
- https://www.sentinelone.com/vulnerability-database/cve-2020-5260/
- https://nsfocusglobal.com/git-credential-disclosure-vulnerability-cve-2020-5260-threat-alert/
- https://flatt.tech/research/posts/clone2leak-your-git-credentials-belong-to-us/
- https://github.blog/open-source/git/git-security-vulnerabilities-announced-5/
- https://git-scm.com/docs/git-credential-store
- https://git-scm.com/book/en/v2/Git-Tools-Credential-Storage
