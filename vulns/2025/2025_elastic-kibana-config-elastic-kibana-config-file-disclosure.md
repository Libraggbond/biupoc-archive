---
title: 'elastic-kibana-config: Elastic Kibana Config - File Disclosure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Elastic Kibana Config
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/elastic-kibana-config.yaml
biupoc_url: https://poc.biu.life/ti/k0BmmEGaKYYRzXRRU-sVD49hu-oZ7riSsMh-JcbtWPrEiil8IrN5m0xGolrWQz0_CZbyFd8qpHArsjOO8Q4h6ZKpaqZwaZVqGtjX
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.6
- https://nuclei-templates.com/vulnerability/dast/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/generic/elastic-kibana-config.yaml
---

# elastic-kibana-config: Elastic Kibana Config - File Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/k0BmmEGaKYYRzXRRU-sVD49hu-oZ7riSsMh-JcbtWPrEiil8IrN5m0xGolrWQz0_CZbyFd8qpHArsjOO8Q4h6ZKpaqZwaZVqGtjX) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Elastic Kibana Config
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Elastic Kibana Config file is exposed.

## PoC

```yaml
id: elastic-kibana-config

info:
  name: Elastic Kibana Config - File Disclosure
  author: DhiyaneshDk
  severity: medium
  description: |
    Elastic Kibana Config file is exposed.
  reference:
    - https://www.elastic.co/guide/en/kibana/current/settings.html
  metadata:
    verified: true
    max-request: 1
    fofa-query: body="kibana.yml"
  tags: exposure,elastic,kibana,files,config,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/kibana.yml'

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains(content_type, "application/octet-stream")'
          - 'contains_all(body, "elasticsearch.username:","elasticsearch.password:")'
        condition: and
# digest: 4a0a00473045022048d59b2b3a52dfe211fb88ea71353dd7200d838fc8a07098b42e7574bda76992022100dd17545759dfa0a8770e2fc66eaf835ad2b0390f4edd6d580280eee805044137:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_elastic-kibana-config-elastic-kibana-config-file-disclosure.yaml`](../../pocs/2025/2025_elastic-kibana-config-elastic-kibana-config-file-disclosure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/elastic-kibana-config.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.6
- https://nuclei-templates.com/vulnerability/dast/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/generic/elastic-kibana-config.yaml
