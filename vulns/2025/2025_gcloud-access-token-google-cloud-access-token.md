---
title: 'gcloud-access-token: Google Cloud Access Token'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud-access-token
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/gcloud-access-token.yaml
biupoc_url: https://poc.biu.life/ti/qqrJmvc70cknJRmokhdDwfxw3hJjATsj7e18-8N2vvssleWubrZH1OP71gpQXz8HcqegC8IqnPYXdl98-V4
references:
- https://docs.cloud.google.com/sdk/gcloud/reference/auth/print-access-token
- https://docs.cloud.google.com/docs/authentication/token-types
- https://developers.google.com/identity/protocols/oauth2
- https://stackoverflow.com/questions/72874673/how-to-authenticate-with-gcloud-using-just-access-token
- https://medium.com/datamindedbe/three-methods-for-obtaining-gcp-access-tokens-7a516a79129a
- https://docs.cloud.google.com/docs/authentication/rest
- https://docs.gitguardian.com/secrets-detection/secrets-detection-engine/detectors/specifics/googlecloud_access_token
- https://github.com/DinoChiesa/get-gcp-access-token
- https://saturncloud.io/blog/how-to-get-an-access-token-from-google-cloud/
- https://cloud.google.com/sdk/gcloud/reference/auth/print-access-token
---

# gcloud-access-token: Google Cloud Access Token

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qqrJmvc70cknJRmokhdDwfxw3hJjATsj7e18-8N2vvssleWubrZH1OP71gpQXz8HcqegC8IqnPYXdl98-V4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-access-token
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Internal Google Cloud access tokens are exposed.

## PoC

```yaml
id: gcloud-access-token

info:
  name: Google Cloud Access Token
  author: DhiyaneshDK
  severity: medium
  description: Internal Google Cloud access tokens are exposed.
  metadata:
    verified: true
    max-request: 2
    shodan-query: html:"access_tokens.db"
  tags: google,cloud,devops,exposure,files,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/access_tokens.db"
      - "{{BaseURL}}/.config/gcloud/access_tokens.db"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'SQLite'
          - 'access_token'
        condition: and

      - type: word
        part: header
        words:
          - 'application/octet-stream'

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100890028d65bc2f588d739eee24abe49b0e3fea0a30bf8d9451fb92f754e8b7d8f02206ff0735feb19ae8f555bd3980e629f2e49a5144557498f74eba21c8229526a20:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-access-token-google-cloud-access-token.yaml`](../../pocs/2025/2025_gcloud-access-token-google-cloud-access-token.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/gcloud-access-token.yaml
- https://docs.cloud.google.com/sdk/gcloud/reference/auth/print-access-token
- https://docs.cloud.google.com/docs/authentication/token-types
- https://developers.google.com/identity/protocols/oauth2
- https://stackoverflow.com/questions/72874673/how-to-authenticate-with-gcloud-using-just-access-token
- https://medium.com/datamindedbe/three-methods-for-obtaining-gcp-access-tokens-7a516a79129a
- https://docs.cloud.google.com/docs/authentication/rest
- https://docs.gitguardian.com/secrets-detection/secrets-detection-engine/detectors/specifics/googlecloud_access_token
- https://github.com/DinoChiesa/get-gcp-access-token
- https://saturncloud.io/blog/how-to-get-an-access-token-from-google-cloud/
- https://cloud.google.com/sdk/gcloud/reference/auth/print-access-token
