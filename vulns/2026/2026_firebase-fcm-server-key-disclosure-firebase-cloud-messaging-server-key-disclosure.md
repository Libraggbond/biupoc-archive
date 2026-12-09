---
title: 'firebase-fcm-server-key-disclosure: Firebase Cloud Messaging - Server Key Disclosure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Firebase Cloud Messaging
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/firebase-fcm-server-key-disclosure.yaml
biupoc_url: https://poc.biu.life/ti/Z_6bHZuc0mzw4S5jOKT2aEJig_Ez0lMpc-MWYJ4I8dQAiW8UaPyxY_T6cJZ6Y9vSj3YETyY2ryjqwTH6fPPZ22zqOHOm_G79QH45iyoUZrXAaqmix_J5KHExwPcD
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/firebase-fcm-server-key-disclosure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/firebase-cloud-messaging-server-key-disclosure_28646
- https://cve.imfht.com/poc_detail/c4b266dae2a4ac3b2d9a52719b8820077f3371fc
- https://www.gitguardian.com/remediation/firebase-cloud-messaging-api-key
- https://firebase.google.com/docs/cloud-messaging/server-environment
---

# firebase-fcm-server-key-disclosure: Firebase Cloud Messaging - Server Key Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Z_6bHZuc0mzw4S5jOKT2aEJig_Ez0lMpc-MWYJ4I8dQAiW8UaPyxY_T6cJZ6Y9vSj3YETyY2ryjqwTH6fPPZ22zqOHOm_G79QH45iyoUZrXAaqmix_J5KHExwPcD) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Firebase Cloud Messaging
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

Detected Firebase Cloud Messaging (FCM) legacy server keys were identified in client-side files. These keys can be used to send push notifications to any device.

## PoC

```yaml
id: firebase-fcm-server-key-disclosure

info:
  name: Firebase Cloud Messaging - Server Key Disclosure
  author: 0x_Akoko
  severity: medium
  description: |
    Detected Firebase Cloud Messaging (FCM) legacy server keys were identified in client-side files. These keys can be used to send push notifications to any device.
  reference:
    - https://firebase.google.com/docs/cloud-messaging
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:L/A:N
    cvss-score: 5.4
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 3
  tags: firebase,google,fcm,server-key,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/"
      - "{{BaseURL}}/firebase-messaging-sw.js"
      - "{{BaseURL}}/manifest.json"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: regex
        part: body
        regex:
          - 'AAAA[A-Za-z0-9_-]{7}:[A-Za-z0-9_-]{140}'

      - type: word
        part: body
        words:
          - "firebaseConfig"
          - "serverKey"
        condition: or

      - type: status
        status:
          - 200

    extractors:
      - type: regex
        name: fcm-server-key
        part: body
        regex:
          - 'AAAA[A-Za-z0-9_-]{7}:[A-Za-z0-9_-]{140}'
# digest: 490a0046304402202133c448c51774e1f84f62b2a589da2b127fc08fee2228fbdeee12fa68c22d6302203a29166f22c0d1c1cbcb69c5426727871dcf4f9f3fe6ed397df46511e8c396cf:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_firebase-fcm-server-key-disclosure-firebase-cloud-messaging-server-key-disclosure.yaml`](../../pocs/2026/2026_firebase-fcm-server-key-disclosure-firebase-cloud-messaging-server-key-disclosure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/firebase-fcm-server-key-disclosure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/firebase-cloud-messaging-server-key-disclosure_28646
- https://cve.imfht.com/poc_detail/c4b266dae2a4ac3b2d9a52719b8820077f3371fc
- https://www.gitguardian.com/remediation/firebase-cloud-messaging-api-key
- https://firebase.google.com/docs/cloud-messaging/server-environment
