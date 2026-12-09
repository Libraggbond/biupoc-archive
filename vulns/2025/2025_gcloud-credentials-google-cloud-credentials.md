---
title: 'gcloud-credentials: Google Cloud Credentials'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud-credentials
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/gcloud-credentials.yaml
biupoc_url: https://poc.biu.life/ti/BqvnWLupW6ca-qPeWKX_tC0DVFUt0vRQROy-oF3YtLxVyhkQG3siFdc_dJHJQ8v6_3CyCF4EX3B6
references:
- https://docs.cloud.google.com/docs/authentication/gcloud
- https://docs.cloud.google.com/docs/authentication/application-default-credentials
- https://console.cloud.google.com/apis/credentials
- https://docs.cloud.google.com/docs/authentication/provide-credentials-adc
- https://docs.cloud.google.com/docs/authentication/api-keys
- https://developers.google.com/workspace/guides/create-credentials
- https://serverfault.com/questions/848580/how-to-use-google-application-credentials-with-gcloud-on-a-server
- https://docs.cloud.google.com/docs/authentication
- https://cloud.google.com/docs/authentication/gcloud#gcloud-credentials
---

# gcloud-credentials: Google Cloud Credentials

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BqvnWLupW6ca-qPeWKX_tC0DVFUt0vRQROy-oF3YtLxVyhkQG3siFdc_dJHJQ8v6_3CyCF4EX3B6) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-credentials
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Google Cloud Crdentials file is exposed.

## PoC

```yaml
id: gcloud-credentials

info:
  name: Google Cloud Credentials
  author: DhiyaneshDK
  severity: medium
  description: Google Cloud Crdentials file is exposed.
  metadata:
    verified: true
    max-request: 2
    shodan-query: html:"credentials.db"
  tags: google,cloud,devops,exposure,files,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/credentials.db"
      - "{{BaseURL}}/.config/gcloud/credentials.db"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'SQLite'
          - 'client_id'
        condition: and

      - type: word
        part: header
        words:
          - 'application/octet-stream'

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100eb6d1f40ebfe1d541b8ecbbbe9ac09a9ac12a9d721b71d5b4bb03db7a71b197b02210093eac0752b2acb9b0e85e582b8bf59791632ffc0fe23acedf2b7f299053d0dd9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-credentials-google-cloud-credentials.yaml`](../../pocs/2025/2025_gcloud-credentials-google-cloud-credentials.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/gcloud-credentials.yaml
- https://docs.cloud.google.com/docs/authentication/gcloud
- https://docs.cloud.google.com/docs/authentication/application-default-credentials
- https://console.cloud.google.com/apis/credentials
- https://docs.cloud.google.com/docs/authentication/provide-credentials-adc
- https://docs.cloud.google.com/docs/authentication/api-keys
- https://developers.google.com/workspace/guides/create-credentials
- https://serverfault.com/questions/848580/how-to-use-google-application-credentials-with-gcloud-on-a-server
- https://docs.cloud.google.com/docs/authentication
- https://cloud.google.com/docs/authentication/gcloud#gcloud-credentials
