---
title: 'elastic-cloud-api-key: Elastic Cloud API Key Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: elastic cloud api key
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/elastic/elastic-cloud-api-key.yaml
biupoc_url: https://poc.biu.life/ti/puwb5obt_Zk-_x8sPxB-SfUzliBQcRfWhyCRwjPZgVkmElmT2CsSSTerU4YtR8daCjSCF04CdHL2bAHVpCKnie7HuY3_M4s
references:
- https://www.elastic.co/docs/deploy-manage/api-keys/elastic-cloud-api-keys
- https://docs.gitguardian.com/secrets-detection/secrets-detection-engine/detectors/specifics/elastic_api_key
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.1
- https://cve.imfht.com/poc_detail/2029120854b41b2a03d88b6bf20e108bf62fdba5
- https://discuss.elastic.co/t/dec-9th-2023-en-detecting-exposed-elastic-cloud-api-keys/348236
- https://www.elastic.co/docs/deploy-manage/api-keys/elasticsearch-api-keys
- https://www.elastic.co/docs/deploy-manage/api-keys
---

# elastic-cloud-api-key: Elastic Cloud API Key Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/puwb5obt_Zk-_x8sPxB-SfUzliBQcRfWhyCRwjPZgVkmElmT2CsSSTerU4YtR8daCjSCF04CdHL2bAHVpCKnie7HuY3_M4s) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：elastic cloud api key
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects Elastic Cloud API keys used for programmatic access to the Elastic Cloud and serverless APIs.

## PoC

```yaml
id: elastic-cloud-api-key

info:
  name: Elastic Cloud API Key Detection
  author: Chemo850
  severity: high
  description: |
    Detects Elastic Cloud API keys used for programmatic access to the Elastic Cloud and serverless APIs.
  reference:
    - https://www.elastic.co/docs/deploy-manage/api-keys/elastic-cloud-api-keys
  classification:
    cwe-id: CWE-522,CWE-540
  metadata:
    verified: true
    max-request: 1
  tags: elastic,exposure,tokens,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "essu_"
      - type: regex
        part: body
        regex:
          - essu_[A-Za-z0-9+/]{80}AAAAA[A-Za-z0-9+/=]{7}

    extractors:
      - type: regex
        part: body
        regex:
          - essu_[A-Za-z0-9+/]{80}AAAAA[A-Za-z0-9+/=]{7}
# digest: 4a0a0047304502205f08fb87c4374967cba03e60a2c5b2775614b9c6eba8de44fd3177cacbe2d7dc022100bb992518b2d67d5e1216f0b14deb60db054501c4bc8644bd950bf10ae3360e78:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_elastic-cloud-api-key-elastic-cloud-api-key-detection.yaml`](../../pocs/2025/2025_elastic-cloud-api-key-elastic-cloud-api-key-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/elastic/elastic-cloud-api-key.yaml
- https://www.elastic.co/docs/deploy-manage/api-keys/elastic-cloud-api-keys
- https://docs.gitguardian.com/secrets-detection/secrets-detection-engine/detectors/specifics/elastic_api_key
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.1
- https://cve.imfht.com/poc_detail/2029120854b41b2a03d88b6bf20e108bf62fdba5
- https://discuss.elastic.co/t/dec-9th-2023-en-detecting-exposed-elastic-cloud-api-keys/348236
- https://www.elastic.co/docs/deploy-manage/api-keys/elasticsearch-api-keys
- https://www.elastic.co/docs/deploy-manage/api-keys
