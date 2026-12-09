---
title: 'fcm-server-key: FCM Server Key'
cve: ''
severity: 高危
type: ''
vendor: ''
product: fcm server key
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/google/fcm-server-key.yaml
biupoc_url: https://poc.biu.life/ti/Si37c87nPFb15Xd6OnTSY2G0n0qxLM1m1vYI2EJX7GF6dBXCNY7XnqJqLEZhixi-ggw
references:
- https://firebase.google.com/docs/cloud-messaging/send/v1-api
- https://stackoverflow.com/questions/37427709/firebase-messaging-where-to-get-server-key
- https://www.reddit.com/r/Firebase/comments/1d7or65/where_do_i_find_the_cloud_messaging_server_key/
- https://buddyboss.com/docs/how-to-get-firebase-server-key-with-cloud-messaging-api-legacy/
- https://docs.kony.com/konylibrary/messaging/kms_console_user_guide/Content/Apps/Generating_Web_FCM_keys.htm
- https://documentation.indigitall.com/docs/fcm-server-key
- https://pushalert.co/documentation/android-app-push-notification/android-get-fcm-sender-id-and-server-key
- https://firebase.google.com/docs/cloud-messaging/server-environment
- https://www.youtube.com/watch?v=lbpbRy4o1ZI
- https://docs.appmachine.com/app-details/firebase/locate-firebase-server-key
---

# fcm-server-key: FCM Server Key

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Si37c87nPFb15Xd6OnTSY2G0n0qxLM1m1vYI2EJX7GF6dBXCNY7XnqJqLEZhixi-ggw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：fcm server key
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

FCM Server Key is leaked.

## PoC

```yaml
id: fcm-server-key

info:
  name: FCM Server Key
  author: absshax
  severity: high
  description: FCM Server Key is leaked.
  reference:
    - https://abss.me/posts/fcm-takeover
  classification:
    cwe-id: CWE-540
  metadata:
    max-request: 1
  tags: exposure,token,google,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    extractors:
      - type: regex
        part: body
        regex:
          - "AAAA[a-zA-Z0-9_-]{7}:[a-zA-Z0-9_-]{140}"
# digest: 4a0a00473045022015b635bb7cb14973cbfe4323897cb637592d18c9b8aa4f7f2e0ffbe7a1670b5802210081c8e45be97059eb9bef31e179beb8b5f1109f4d6c730d48e8fd7dc372b0a24c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_fcm-server-key-fcm-server-key.yaml`](../../pocs/2025/2025_fcm-server-key-fcm-server-key.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/google/fcm-server-key.yaml
- https://firebase.google.com/docs/cloud-messaging/send/v1-api
- https://stackoverflow.com/questions/37427709/firebase-messaging-where-to-get-server-key
- https://www.reddit.com/r/Firebase/comments/1d7or65/where_do_i_find_the_cloud_messaging_server_key/
- https://buddyboss.com/docs/how-to-get-firebase-server-key-with-cloud-messaging-api-legacy/
- https://docs.kony.com/konylibrary/messaging/kms_console_user_guide/Content/Apps/Generating_Web_FCM_keys.htm
- https://documentation.indigitall.com/docs/fcm-server-key
- https://pushalert.co/documentation/android-app-push-notification/android-get-fcm-sender-id-and-server-key
- https://firebase.google.com/docs/cloud-messaging/server-environment
- https://www.youtube.com/watch?v=lbpbRy4o1ZI
- https://docs.appmachine.com/app-details/firebase/locate-firebase-server-key
