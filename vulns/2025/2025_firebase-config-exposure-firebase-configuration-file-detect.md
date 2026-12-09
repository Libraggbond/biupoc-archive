---
title: 'firebase-config-exposure: Firebase Configuration File - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Firebase
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/firebase-config-exposure.yaml
biupoc_url: https://poc.biu.life/ti/i4H9Q7UUc_v0VSTcdybws_vY1DjyDmYat97Yok9kBhcp43Uqng46A7a8zEXmtRIw9TszQfR0aa2aFBK8DG7dBlWwxvF7-Skd-MC12A
references:
- https://www.akto.io/test/firebase-config-exposure
- https://github.com/projectdiscovery/nuclei-templates/blob/main/exposures/configs/firebase-config-exposure.yaml
- https://medium.com/@secshubhamsharma/bug-hunting-101-the-firebase-misconfig-that-earned-me-a-bounty-dd600cef8ade
- https://www.reddit.com/r/Firebase/comments/o859da/safe_to_exposes_firebase_config_in_production/
- https://stackoverflow.com/questions/47768712/how-to-hide-firebase-config-file-hide-apikey-authdomain-databaseurl-etc
- https://medium.com/@sagard5192/firebase-security-why-you-should-never-expose-config-details-629d092f83ec
- https://vibe-eval.com/firebase-scanner/
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/firebase-config-exposure%20-1.yaml
- https://firebase.google.com/docs/projects/learn-more#config-files-objects
- https://www.youtube.com/watch?v=PrUlW0nNpF4
---

# firebase-config-exposure: Firebase Configuration File - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/i4H9Q7UUc_v0VSTcdybws_vY1DjyDmYat97Yok9kBhcp43Uqng46A7a8zEXmtRIw9TszQfR0aa2aFBK8DG7dBlWwxvF7-Skd-MC12A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Firebase
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Firebase configuration file was detected.

## PoC

```yaml
id: firebase-config-exposure

info:
  name: Firebase Configuration File - Detect
  author: geeknik
  severity: medium
  description: Firebase configuration file was detected.
  reference:
    - https://github.com/firebase/firebaseui-web/blob/master/demo/public/sample-config.js
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 3
  tags: firebase,exposure,config,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"
      - "{{BaseURL}}/public/config.js"
      - "{{BaseURL}}/config.js"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "apiKey:"
          - "authDomain:"
          - "databaseURL:"
          - "storageBucket:"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100f227e1b8c1c8700fa10e7a19f2b509173f815026d02a7322342951cf1927039302207c22b383728d9ce41a0077c74665760ee4b2bb6dd8d214e9cf588e894dff978d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_firebase-config-exposure-firebase-configuration-file-detect.yaml`](../../pocs/2025/2025_firebase-config-exposure-firebase-configuration-file-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/firebase-config-exposure.yaml
- https://www.akto.io/test/firebase-config-exposure
- https://github.com/projectdiscovery/nuclei-templates/blob/main/exposures/configs/firebase-config-exposure.yaml
- https://medium.com/@secshubhamsharma/bug-hunting-101-the-firebase-misconfig-that-earned-me-a-bounty-dd600cef8ade
- https://www.reddit.com/r/Firebase/comments/o859da/safe_to_exposes_firebase_config_in_production/
- https://stackoverflow.com/questions/47768712/how-to-hide-firebase-config-file-hide-apikey-authdomain-databaseurl-etc
- https://medium.com/@sagard5192/firebase-security-why-you-should-never-expose-config-details-629d092f83ec
- https://vibe-eval.com/firebase-scanner/
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/firebase-config-exposure%20-1.yaml
- https://firebase.google.com/docs/projects/learn-more#config-files-objects
- https://www.youtube.com/watch?v=PrUlW0nNpF4
