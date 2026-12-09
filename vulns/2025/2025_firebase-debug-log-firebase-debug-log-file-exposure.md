---
title: 'firebase-debug-log: Firebase Debug Log File Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Firebase Debug Log
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/firebase-debug-log.yaml
biupoc_url: https://poc.biu.life/ti/ENRdNgCD9jKzY7hcuQS9WYEPrBhOH_Eyt4bra3JyAwDR8JvVp0B-T8pJC5DcDDrJdlaOivPMdSSwThgixdKYKMsD6A
references:
- https://s4e.io/tools/firebase-log-exposure-scanner
- https://github.com/firebase/firebase-tools/issues/9982
- https://stackoverflow.com/questions/62127306/where-can-i-find-firebase-debug-log-to-understand-why-emulators-did-not-cleanly
- https://github.com/firebase/firebase-tools/issues/8736
- https://firebase.google.com/docs/analytics/debugview
- https://medium.com/@secshubhamsharma/bug-hunting-101-the-firebase-misconfig-that-earned-me-a-bounty-dd600cef8ade
- https://firebase.google.com/docs/rules/insecure-rules
- https://github.com/aw-junaid/bug-bounty/blob/main/resources/cheatsheets/Firebase%20Security%20Testing.md
---

# firebase-debug-log: Firebase Debug Log File Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ENRdNgCD9jKzY7hcuQS9WYEPrBhOH_Eyt4bra3JyAwDR8JvVp0B-T8pJC5DcDDrJdlaOivPMdSSwThgixdKYKMsD6A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Firebase Debug Log
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Firebase debug log file was exposed.

## PoC

```yaml
id: firebase-debug-log

info:
  name: Firebase Debug Log File Exposure
  author: Hardik-Solanki
  severity: low
  description: Firebase debug log file was exposed.
  reference:
    - https://github.com/maurosoria/dirsearch/blob/master/db/dicc.txt
  metadata:
    verified: true
    max-request: 1
    github-query: filename:firebase-debug.log
  tags: exposure,firebase,logs,debug,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/firebase-debug.log"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '[debug]'
          - 'firebase'
          - 'googleapis.com'
        condition: and

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100f7cdc0f1c1ef0070164bb3d74beab0ef345065b79b85e0ed0810a5ed967962e30221008f37ed10aa0d76eb323b1f5500fd455d4933c6d9d40d2f37c014898a0c981404:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_firebase-debug-log-firebase-debug-log-file-exposure.yaml`](../../pocs/2025/2025_firebase-debug-log-firebase-debug-log-file-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/firebase-debug-log.yaml
- https://s4e.io/tools/firebase-log-exposure-scanner
- https://github.com/firebase/firebase-tools/issues/9982
- https://stackoverflow.com/questions/62127306/where-can-i-find-firebase-debug-log-to-understand-why-emulators-did-not-cleanly
- https://github.com/firebase/firebase-tools/issues/8736
- https://firebase.google.com/docs/analytics/debugview
- https://medium.com/@secshubhamsharma/bug-hunting-101-the-firebase-misconfig-that-earned-me-a-bounty-dd600cef8ade
- https://firebase.google.com/docs/rules/insecure-rules
- https://github.com/aw-junaid/bug-bounty/blob/main/resources/cheatsheets/Firebase%20Security%20Testing.md
