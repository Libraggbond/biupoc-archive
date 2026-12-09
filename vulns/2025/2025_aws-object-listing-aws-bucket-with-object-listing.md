---
title: 'aws-object-listing: AWS bucket with Object listing'
cve: ''
severity: 低危
type: ''
vendor: ''
product: AWS
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aws/aws-object-listing.yaml
biupoc_url: https://poc.biu.life/ti/Z6KCYOu8fp-IFMx8DjRbOPW-qTPapwpRC_jRVrbXs_6QAG0lPMWfgvr4XuuU7Hdm4ErSqWj84ul_GUS1u_xBso4
references:
- https://s4e.io/tools/aws-bucket-with-object-listing-vulnerability-scanner
- https://github.com/reewardius/aws-enumeration
- https://cloudbreach.io/blog/intro-to-aws-enumeration-part-1/
- https://github.com/projectdiscovery/nuclei-templates/issues/10046
- https://docs.aws.amazon.com/cli/latest/reference/s3api/list-objects.html
- https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListObjects.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/ListingKeysUsingAPIs.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/organizing-objects.html
- https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3/ls.html
- https://www.baeldung.com/java-aws-s3-list-bucket-objects
---

# aws-object-listing: AWS bucket with Object listing

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Z6KCYOu8fp-IFMx8DjRbOPW-qTPapwpRC_jRVrbXs_6QAG0lPMWfgvr4XuuU7Hdm4ErSqWj84ul_GUS1u_xBso4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：AWS
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Object listing is enabled in AWS bucket.

## PoC

```yaml
id: aws-object-listing

info:
  name: AWS bucket with Object listing
  author: pdteam
  severity: low
  description: Object listing is enabled in AWS bucket.
  reference:
    - https://mikey96.medium.com/cloud-based-storage-misconfigurations-critical-bounties-361647f78a29
  metadata:
    max-request: 1
  tags: aws,misconfig,bucket,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    max-size: 1000

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<ListBucketResult xmlns='

      - type: word
        part: header
        words:
          - application/xml

      - type: word
        part: header
        words:
          - "x-goog-metageneration"
          - "x-goog-generation"
        case-insensitive: true
        negative: true

    extractors:
      - type: regex
        part: body
        group: 1
        regex:
          - '<Name>([a-z0-9-._]+)'
# digest: 490a0046304402203054924f3f7581915c1a235416a1872de7a463e128e5be0784ca841c46618c10022044500befaaa794a6315e58a7c87fec7f66c300bc71e3e68b03e905fac688ad9f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_aws-object-listing-aws-bucket-with-object-listing.yaml`](../../pocs/2025/2025_aws-object-listing-aws-bucket-with-object-listing.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aws/aws-object-listing.yaml
- https://s4e.io/tools/aws-bucket-with-object-listing-vulnerability-scanner
- https://github.com/reewardius/aws-enumeration
- https://cloudbreach.io/blog/intro-to-aws-enumeration-part-1/
- https://github.com/projectdiscovery/nuclei-templates/issues/10046
- https://docs.aws.amazon.com/cli/latest/reference/s3api/list-objects.html
- https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListObjects.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/ListingKeysUsingAPIs.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/organizing-objects.html
- https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3/ls.html
- https://www.baeldung.com/java-aws-s3-list-bucket-objects
