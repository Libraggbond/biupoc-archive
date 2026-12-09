---
title: 'ibm-cloud-bucket-exposure: IBM Cloud Object Storage - Bucket Exposure'
cve: ''
severity: ''
type: ''
vendor: ''
product: IBM Cloud Object Storage
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/ibm/ibm-cloud-bucket-exposure.yaml
biupoc_url: https://poc.biu.life/ti/cCGos8YGe04ePEF_BazJuwzNODjFTgYTitO_QN7jw28zxeJ6SjRduih5rmymhs9hBMs6HaAs-3kfTCwPWSLcmG-9w4HaOYV_3T6nbAhfV3xCrKY
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/ibm/ibm-cloud-bucket-exposure.yaml
- https://changes.detectify.com/en/now-testing-for-the-following-vulnerabilities-AQSVyPzu
- https://cve.imfht.com/poc_detail/30fb059935fbad0ccfa56f444fd2f539465d9fe9
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://t3rry1ng.com/blog/nuclei-poc-2026-01-20
- https://github.com/projectdiscovery/nuclei-templates
- https://cloud.ibm.com/docs/cloud-object-storage?topic=cloud-object-storage-getting-started-cloud-object-storage
---

# ibm-cloud-bucket-exposure: IBM Cloud Object Storage - Bucket Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cCGos8YGe04ePEF_BazJuwzNODjFTgYTitO_QN7jw28zxeJ6SjRduih5rmymhs9hBMs6HaAs-3kfTCwPWSLcmG-9w4HaOYV_3T6nbAhfV3xCrKY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：IBM Cloud Object Storage
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

IBM Cloud Object Storage bucket is publicly accessible, potentially exposing sensitive files and data. Public bucket listing allows enumeration of stored objects.

## PoC

```yaml
id: ibm-cloud-bucket-exposure

info:
  name: IBM Cloud Object Storage - Bucket Exposure
  author: 0x_Akoko
  severity: unknown
  description: |
    IBM Cloud Object Storage bucket is publicly accessible, potentially exposing sensitive files and data. Public bucket listing allows enumeration of stored objects.
  reference:
    - https://cloud.ibm.com/docs/cloud-object-storage
    - https://cloud.ibm.com/docs/cloud-object-storage?topic=cloud-object-storage-iam-bucket-permissions
  metadata:
    verified: true
    max-request: 2
    shodan-query: ssl.cert.subject.cn:"cloud-object-storage.appdomain.cloud"
    fofa-query: host="cloud-object-storage.appdomain.cloud"
  tags: ibm,cloud,bucket,exposure,misconfig,s3,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"
      - "{{BaseURL}}/?list-type=2"

    stop-at-first-match: true

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_all(body, "<ListBucketResult", "<Name>")'
          - 'contains_any(tolower(header), "ibm-sse-kp-enabled", "ibm-sse-kp-customer-root-key-crn", "ibm-")'
          - 'contains_any(tolower(content_type), "application/xml", "text/xml")'
        condition: and

    extractors:
      - type: regex
        name: bucket-name
        part: body
        group: 1
        regex:
          - "<Name>([^<]+)</Name>"
# digest: 4b0a00483046022100a13275a0c5cb277b92ea8eea8770f71e3956458c5396d7ba484061599de130da022100d80d4ac4f525122f30387cfefa17bd8189478ed0566161786bcacbaa8b696ce4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_ibm-cloud-bucket-exposure-ibm-cloud-object-storage-bucket-exposure.yaml`](../../pocs/2026/2026_ibm-cloud-bucket-exposure-ibm-cloud-object-storage-bucket-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/ibm/ibm-cloud-bucket-exposure.yaml
- https://changes.detectify.com/en/now-testing-for-the-following-vulnerabilities-AQSVyPzu
- https://cve.imfht.com/poc_detail/30fb059935fbad0ccfa56f444fd2f539465d9fe9
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://t3rry1ng.com/blog/nuclei-poc-2026-01-20
- https://github.com/projectdiscovery/nuclei-templates
- https://cloud.ibm.com/docs/cloud-object-storage?topic=cloud-object-storage-getting-started-cloud-object-storage
