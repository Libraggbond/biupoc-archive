---
title: 'firebase-detect: firebase detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: firebase-detect
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/google/firebase-detect.yaml
biupoc_url: https://poc.biu.life/ti/I-HL5VOBrypkQQHoow6j05M5-nCJwXP7EAbY8dLWfmRqpJiT_pqsHXnKVjX5_w
references:
- https://firebase.google.com/docs/app-check
- https://firebase.google.com/docs/firestore/solutions/presence
- https://stackoverflow.com/questions/69882473/how-does-firebase-detect-the-existence-of-an-user
- https://abdulazizyesuf.medium.com/detecting-user-presence-using-firebase-firestore-real-time-database-and-cloud-functions-in-a-4d1039a76764
- https://gist.github.com/jsmithdev/0cd6c6ae4ec53fe45ecf732fd7456dfd
- https://stackoverflow.com/questions/37873608/how-do-i-detect-if-a-user-is-already-logged-in-firebase
- https://firebase.google.com/docs/auth
- https://rnfirebase.io/database/presence-detection
- https://status.firebase.google.com/
- https://vibe-eval.com/firebase-scanner/
---

# firebase-detect: firebase detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/I-HL5VOBrypkQQHoow6j05M5-nCJwXP7EAbY8dLWfmRqpJiT_pqsHXnKVjX5_w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：firebase-detect
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: firebase-detect

info:
  name: firebase detect
  author: organiccrap
  severity: low
  reference:
    - http://ghostlulz.com/google-exposed-firebase-database/
  metadata:
    max-request: 1
  tags: tech,firebase,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}/.settings/rules.json?auth=FIREBASE_SECRET"

    matchers:
      - type: word
        words:
          - "Could not parse auth token"
        part: body
# digest: 4a0a00473045022100e0a0b61688cdab634e9acc62019f0bfdc06a5bf092111f5c6b75058f8073209302203bf1a39538383ebf47001ee7176aa2559db04f70fb2d95536da33344fd1409fb:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_firebase-detect-firebase-detect.yaml`](../../pocs/2025/2025_firebase-detect-firebase-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/google/firebase-detect.yaml
- https://firebase.google.com/docs/app-check
- https://firebase.google.com/docs/firestore/solutions/presence
- https://stackoverflow.com/questions/69882473/how-does-firebase-detect-the-existence-of-an-user
- https://abdulazizyesuf.medium.com/detecting-user-presence-using-firebase-firestore-real-time-database-and-cloud-functions-in-a-4d1039a76764
- https://gist.github.com/jsmithdev/0cd6c6ae4ec53fe45ecf732fd7456dfd
- https://stackoverflow.com/questions/37873608/how-do-i-detect-if-a-user-is-already-logged-in-firebase
- https://firebase.google.com/docs/auth
- https://rnfirebase.io/database/presence-detection
- https://status.firebase.google.com/
- https://vibe-eval.com/firebase-scanner/
