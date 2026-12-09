---
title: 'fcm-api-key: Firebase Cloud Messaging Token'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Firebase Cloud Messaging
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/fcm-api-key.yaml
biupoc_url: https://poc.biu.life/ti/5n8pX1-2vpO7uxZnMbksdRIP6ji0c4gMv_K3Uy6O8cJ83aWLVWABmfs9AXKBxyBnG5xTfc2-e88yLzPMadR-dkRUsg
references:
- https://firebase.google.com/docs/projects/api-keys
- https://stackoverflow.com/questions/37337512/where-can-i-find-the-api-key-for-firebase-cloud-messaging
- https://docs.gitguardian.com/secrets-detection/secrets-detection-engine/detectors/specifics/fcm_api_key
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/secrets-policies/secrets-policy-index/git-secrets-88
- https://firebase.google.com/docs/cloud-messaging/send/v1-api
- https://academy.insiderone.com/docs/firebase-cloud-messaging-api
- https://docs.kony.com/konylibrary/messaging/kms_console_user_guide/Content/Apps/Generating_Web_FCM_keys.htm
- https://medium.com/@ThatJenPerson/authenticating-firebase-cloud-messaging-http-v1-api-requests-e9af3e0827b8
- https://firebase.google.com/docs/cloud-messaging/topic-messaging
- https://docs.novu.co/platform/integrations/push/fcm
---

# fcm-api-key: Firebase Cloud Messaging Token

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5n8pX1-2vpO7uxZnMbksdRIP6ji0c4gMv_K3Uy6O8cJ83aWLVWABmfs9AXKBxyBnG5xTfc2-e88yLzPMadR-dkRUsg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Firebase Cloud Messaging
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: fcm-api-key

info:
  name: Firebase Cloud Messaging Token
  author: Devang-Solanki
  severity: medium
  tags: file,keys,token,fcm,firebase,google
file:
  - extensions:
      - all

    extractors:
      - type: regex
        regex:
          - '[A-Za-z0-9-_]+:APA91b[A-Za-z0-9-_#]+'
# digest: 4b0a004830460221008836d92c97a4e9f34e3b16e134026fa3a7ff597e74f9e3148f4a4db53f1ff746022100f72542dd51916482513f1011dae6cde2de9f148570fb4ff2aac0d39ba2a286fc:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_fcm-api-key-firebase-cloud-messaging-token.yaml`](../../pocs/2025/2025_fcm-api-key-firebase-cloud-messaging-token.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/fcm-api-key.yaml
- https://firebase.google.com/docs/projects/api-keys
- https://stackoverflow.com/questions/37337512/where-can-i-find-the-api-key-for-firebase-cloud-messaging
- https://docs.gitguardian.com/secrets-detection/secrets-detection-engine/detectors/specifics/fcm_api_key
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/secrets-policies/secrets-policy-index/git-secrets-88
- https://firebase.google.com/docs/cloud-messaging/send/v1-api
- https://academy.insiderone.com/docs/firebase-cloud-messaging-api
- https://docs.kony.com/konylibrary/messaging/kms_console_user_guide/Content/Apps/Generating_Web_FCM_keys.htm
- https://medium.com/@ThatJenPerson/authenticating-firebase-cloud-messaging-http-v1-api-requests-e9af3e0827b8
- https://firebase.google.com/docs/cloud-messaging/topic-messaging
- https://docs.novu.co/platform/integrations/push/fcm
