---
title: 'google-services-json: Google Service Json'
cve: ''
severity: 低危
type: ''
vendor: ''
product: google services json
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/google-services-json.yaml
biupoc_url: https://poc.biu.life/ti/LBtsBiQuU3YR1QZ7nhQTsWGLZg77lEXDBJL_eNx_ws4PdvUoB5WbxKDwu0HzYS4g7JHTe-akK0I
references:
- https://firebase.google.com/docs/android/setup
- https://developers.google.com/android/guides/google-services-plugin
- https://support.google.com/firebase/answer/7015592?hl=en
- https://stackoverflow.com/questions/78257327/where-to-get-google-services-json-file
- https://alphatech.technology/Howto-Entry-srk/Google-Services-Json-bek/
- https://medium.com/nerd-for-tech/secure-your-firebases-google-services-json-file-in-android-16680f8e5fb4
- https://www.youtube.com/watch?v=w1EPb-Jl1_U
- https://www.youtube.com/watch?v=ixp7X9eaVFc
- https://blog.deveshrx.com/firebase-without-google-services-json-in-android-app-project
- https://pushalert.co/documentation/android-app-push-notification/adding-firebase-configuration-google-services-json-to-android-app
---

# google-services-json: Google Service Json

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LBtsBiQuU3YR1QZ7nhQTsWGLZg77lEXDBJL_eNx_ws4PdvUoB5WbxKDwu0HzYS4g7JHTe-akK0I) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：google services json
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

google-services.json internal file is exposed.

## PoC

```yaml
id: google-services-json

info:
  name: Google Service Json
  author: DhiyaneshDK
  severity: low
  description: google-services.json internal file is exposed.
  reference:
    - https://www.exploit-db.com/ghdb/6886
  metadata:
    verified: true
    max-request: 3
    google-query: intitle:"index of" "google-services.json"
  tags: google,cloud,exposure,files,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/google-services.json"
      - "{{BaseURL}}/app/google-services.json"
      - "{{BaseURL}}/android/app/google-services.json"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'storage_bucket'
          - 'oauth_client'
        condition: and

      - type: status
        status:
          - 200
# digest: 490a0046304402201a19149990eb16c915d2883f46f8a4a372a834223bc6adf2e7e73d40eeb0e06e02201131e9bd7af3cc4add972d50c8232cb1f8b1be5a6ccaacb65bc99337e49f5a9c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_google-services-json-google-service-json.yaml`](../../pocs/2025/2025_google-services-json-google-service-json.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/google-services-json.yaml
- https://firebase.google.com/docs/android/setup
- https://developers.google.com/android/guides/google-services-plugin
- https://support.google.com/firebase/answer/7015592?hl=en
- https://stackoverflow.com/questions/78257327/where-to-get-google-services-json-file
- https://alphatech.technology/Howto-Entry-srk/Google-Services-Json-bek/
- https://medium.com/nerd-for-tech/secure-your-firebases-google-services-json-file-in-android-16680f8e5fb4
- https://www.youtube.com/watch?v=w1EPb-Jl1_U
- https://www.youtube.com/watch?v=ixp7X9eaVFc
- https://blog.deveshrx.com/firebase-without-google-services-json-in-android-app-project
- https://pushalert.co/documentation/android-app-push-notification/adding-firebase-configuration-google-services-json-to-android-app
