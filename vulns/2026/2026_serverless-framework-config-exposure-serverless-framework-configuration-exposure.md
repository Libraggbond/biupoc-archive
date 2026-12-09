---
title: 'serverless-framework-config-exposure: Serverless Framework - Configuration Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: ''
published: '2026-10-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/serverless-framework-config-exposure.yaml
biupoc_url: https://poc.biu.life/ti/-6_d_XmLr_cbM6kY3OdDNHLQSrUFVUqZUFBd5NFLO4ffyKQz5_-HsnZieH1OkjDXhtTyLb4pwLUoF1czXfh1LJhDMto-xdFHOvC69v0_T5oGzCjJ_PQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/serverless-framework-config-exposure.yaml
---

# serverless-framework-config-exposure: Serverless Framework - Configuration Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-6_d_XmLr_cbM6kY3OdDNHLQSrUFVUqZUFBd5NFLO4ffyKQz5_-HsnZieH1OkjDXhtTyLb4pwLUoF1czXfh1LJhDMto-xdFHOvC69v0_T5oGzCjJ_PQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **收录日期**：2026-10-08
- **PoC 状态**：Public

## 描述

A Serverless Framework configuration file (serverless.yml) was found exposed on the web server. The file describes the service, cloud provider, functions and often provider level environment variables, IAM statements and plugin settings, which can disclose the application architecture and occasionally hardcoded secrets to an unauthenticated visitor.

## PoC

```yaml
id: serverless-framework-config-exposure

info:
  name: Serverless Framework - Configuration Exposure
  author: ChrisJr404
  severity: medium
  description: |
    A Serverless Framework configuration file (serverless.yml) was found exposed on the web server. The file describes the service, cloud provider, functions and often provider level environment variables, IAM statements and plugin settings, which can disclose the application architecture and occasionally hardcoded secrets to an unauthenticated visitor.
  reference:
    - https://www.serverless.com/framework/docs/providers/aws/guide/serverless.yml
    - https://www.serverless.com/framework/docs/providers/aws/guide/functions
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 2
    google-query: intitle:"index of" "serverless.yml"
  tags: exposure,config,serverless,iac,aws

http:
  - method: GET
    path:
      - "{{BaseURL}}/serverless.yml"
      - "{{BaseURL}}/serverless.yaml"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "service:"
          - "provider:"
          - "functions:"
        condition: and

      - type: word
        part: header
        words:
          - "text/html"
        negative: true

      - type: status
        status:
          - 200

    extractors:
      - type: regex
        part: body
        group: 1
        regex:
          - 'service:\s*([a-zA-Z0-9_-]+)'
# digest: 490a00463044022064059644afbdbcc1df5017890383277474837125ba27ba5ad70a269bafb01b27022070994c4dea4ff22567b6016ee7ee591929015daba32a6dc49bed95da68619dac:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_serverless-framework-config-exposure-serverless-framework-configuration-exposure.yaml`](../../pocs/2026/2026_serverless-framework-config-exposure-serverless-framework-configuration-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/serverless-framework-config-exposure.yaml
