---
title: 'google-api-private-key: Google Api Private Key'
cve: ''
severity: 中危
type: ''
vendor: ''
product: google-api-private-key
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/google-api-private-key.yaml
biupoc_url: https://poc.biu.life/ti/PtmXFLnrKBlAWanVDJD6VHRce-_Bl7OleGvZI9CZ6TwYNHl1PZ1Y6ck3VBtZUNe0Hgv3oICLKxHDP3xqwyA
references:
- https://docs.cloud.google.com/docs/authentication/api-keys
- https://developers.google.com/workspace/guides/create-credentials
- https://stackoverflow.com/questions/20413139/google-oauth2-how-to-get-private-key-for-service-account
- https://support.google.com/googleapi/answer/6158862?hl=en
- https://docs.cloud.google.com/iam/docs/keys-create-delete
- https://cloud.google.com/docs/authentication/api-keys
- https://developers.google.com/identity/protocols/oauth2
- https://github.com/pimcore/demo/blob/master/config/pimcore/google-api-private-key.json
- https://docs.pimcore.com/platform/2025.3/Google_Marketing/Google_Services_Integration/
---

# google-api-private-key: Google Api Private Key

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PtmXFLnrKBlAWanVDJD6VHRce-_Bl7OleGvZI9CZ6TwYNHl1PZ1Y6ck3VBtZUNe0Hgv3oICLKxHDP3xqwyA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：google-api-private-key
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Google API private keys are exposed in files.

## PoC

```yaml
id: google-api-private-key

info:
  name: Google Api Private Key
  author: DhiyaneshDK
  severity: medium
  description: Google API private keys are exposed in files.
  reference:
    - https://www.exploit-db.com/ghdb/6037
  metadata:
    verified: true
    max-request: 3
    google-query: intitle:"index of" "google-api-private-key.json"
  tags: exposure,cloud,google,devops,files,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/google-api-private-key.json"
      - "{{BaseURL}}/app/config/pimcore/google-api-private-key.json"
      - "{{BaseURL}}/pimcore/app/config/pimcore/google-api-private-key.json"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'private_key_id'
          - 'private_key'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a0047304502207d5675e9d264d81fc246e777bec837a4513678b9a92afb3757a73e318fdca3880221008700d76b4e7e22286e9e99f22617adf49a4c17ecfb97985de03c2981500d467e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_google-api-private-key-google-api-private-key.yaml`](../../pocs/2025/2025_google-api-private-key-google-api-private-key.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/google-api-private-key.yaml
- https://docs.cloud.google.com/docs/authentication/api-keys
- https://developers.google.com/workspace/guides/create-credentials
- https://stackoverflow.com/questions/20413139/google-oauth2-how-to-get-private-key-for-service-account
- https://support.google.com/googleapi/answer/6158862?hl=en
- https://docs.cloud.google.com/iam/docs/keys-create-delete
- https://cloud.google.com/docs/authentication/api-keys
- https://developers.google.com/identity/protocols/oauth2
- https://github.com/pimcore/demo/blob/master/config/pimcore/google-api-private-key.json
- https://docs.pimcore.com/platform/2025.3/Google_Marketing/Google_Services_Integration/
