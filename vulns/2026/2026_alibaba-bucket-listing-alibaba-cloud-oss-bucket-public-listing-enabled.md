---
title: 'alibaba-bucket-listing: Alibaba Cloud OSS Bucket - Public Listing Enabled'
cve: ''
severity: ''
type: ''
vendor: 阿里云
product: Alibaba Cloud OSS Bucket
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/alibaba-bucket-listing.yaml
biupoc_url: https://poc.biu.life/ti/gTu92WP3D_CbdTzlFUspKrINBVie2jjdtQ5lbJ3f6pbL6F1eubX1s6BO87OxkmZG9eS_Gt1NYwJBETHaL-5whkX7VQwvZSwrpuwjRR5yXl3lvAtq_xY
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/alibaba-bucket-listing.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://s4e.io/tools/alibaba-cloud-oss-bucket-public-listing-enabled-detection-scanner
- https://cve.imfht.com/poc_detail/aa27bbc159a7c6abf6218f50ce1dd86a0cef1d0d
- https://orca.security/resources/blog/alicloud-oss-bucket-is-public/
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/alibaba-cloud/AlibabaCloud-OSS/publicly-accessible-oss-bucket.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/alibaba-policies/alibaba-general-policies/ensure-alibaba-cloud-oss-bucket-is-not-accessible-to-public
---

# alibaba-bucket-listing: Alibaba Cloud OSS Bucket - Public Listing Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gTu92WP3D_CbdTzlFUspKrINBVie2jjdtQ5lbJ3f6pbL6F1eubX1s6BO87OxkmZG9eS_Gt1NYwJBETHaL-5whkX7VQwvZSwrpuwjRR5yXl3lvAtq_xY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：Alibaba Cloud OSS Bucket
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

Alibaba Cloud Object Storage Service (OSS) bucket is publicly accessible and allows anonymous listing of objects. This misconfiguration can expose sensitive data, lead to data breaches, and result in unexpected charges on the Alibaba Cloud bill.

## PoC

```yaml
id: alibaba-bucket-listing

info:
  name: Alibaba Cloud OSS Bucket - Public Listing Enabled
  author: 0x_Akoko
  severity: unknown
  description: |
    Alibaba Cloud Object Storage Service (OSS) bucket is publicly accessible and allows anonymous listing of objects. This misconfiguration can expose sensitive data, lead to data breaches, and result in unexpected charges on the Alibaba Cloud bill.
  reference:
    - https://www.alibabacloud.com/help/en/oss/user-guide/block-public-access
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-OSS/publicly-accessible-oss-bucket.html
  metadata:
    verified: true
    max-request: 1
    google-query: site:aliyuncs.com "ListBucketResult" "<Contents>"
  tags: alibaba,cloud,bucket,misconfig,exposure,devops,cicd,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains(content_type, "application/xml")'
          - 'contains(header, "AliyunOSS")'
          - 'contains_all(body, "<ListBucketResult", "<Name>", "<Contents>", "<Key>")'
        condition: and

    extractors:
      - type: regex
        part: body
        group: 1
        regex:
          - '<Name>([^<]+)</Name>'
# digest: 4a0a00473045022003b0720eee60f258134649c88f1710ba250b46c282639b937164baf3539f7c3f022100cd6e0e9a2b1f2d4e615bf84af32c104103e8331cc3c9d007b007d5d21bcc0cec:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_alibaba-bucket-listing-alibaba-cloud-oss-bucket-public-listing-enabled.yaml`](../../pocs/2026/2026_alibaba-bucket-listing-alibaba-cloud-oss-bucket-public-listing-enabled.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/alibaba-bucket-listing.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://s4e.io/tools/alibaba-cloud-oss-bucket-public-listing-enabled-detection-scanner
- https://cve.imfht.com/poc_detail/aa27bbc159a7c6abf6218f50ce1dd86a0cef1d0d
- https://orca.security/resources/blog/alicloud-oss-bucket-is-public/
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/alibaba-cloud/AlibabaCloud-OSS/publicly-accessible-oss-bucket.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/alibaba-policies/alibaba-general-policies/ensure-alibaba-cloud-oss-bucket-is-not-accessible-to-public
