---
title: 'aws-s3-explorer: Amazon Web Services S3 Explorer - Detect'
cve: ''
severity: 中危
type: ''
vendor: amazon
product: aws s3 explorer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aws/aws-s3-explorer.yaml
biupoc_url: https://poc.biu.life/ti/mK5ryRshppJ-DwcfJAb6XejkHAudy0tc7KB30Bv986z4e3Wuzjet6M2GuMf1ss-wcEzXELJu4hNU7jv-a_FvsrugCHjyFOysXH7WfQ
references:
- https://github.com/BioDepot/aws-s3-explorer
- https://github.com/Authress-Engineering/aws-s3-explorer
- https://aws.amazon.com/s3/features/storage-browser/
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-browser.html
- https://s3browser.com/
- https://github.com/jupierce/aws-s3-web-browser-file-listing
- https://ui.docs.amplify.aws/react/connected-components/storage/storage-browser
- https://cadcat.s3.amazonaws.com/index.html
- https://data.openei.org/s3_viewer
- https://aws.amazon.com/blogs/aws/connect-users-to-data-through-your-apps-with-storage-browser-for-amazon-s3/
---

# aws-s3-explorer: Amazon Web Services S3 Explorer - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mK5ryRshppJ-DwcfJAb6XejkHAudy0tc7KB30Bv986z4e3Wuzjet6M2GuMf1ss-wcEzXELJu4hNU7jv-a_FvsrugCHjyFOysXH7WfQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：aws s3 explorer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Amazon Web Services S3 Explorer page was detected. Page contains links to sensitive information.

## PoC

```yaml
id: aws-s3-explorer

info:
  name: Amazon Web Services S3 Explorer - Detect
  author: DhiyaneshDk
  severity: medium
  description: Amazon Web Services S3 Explorer page was detected. Page contains links to sensitive information.
  reference:
    - https://www.exploit-db.com/ghdb/7967
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
    cpe: cpe:2.3:a:amazon:aws_javascript_s3_explorer:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    google-query: inurl:s3.amazonaws.com intitle:"AWS S3 Explorer"
    product: aws_javascript_s3_explorer
    vendor: amazon
  tags: s3,edb,misconfig,aws,amazon,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/index.html"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '<title>AWS S3 Explorer</title>'

      - type: word
        part: header
        words:
          - text/html

      - type: status
        status:
          - 200
# digest: 4a0a0047304502204f1208bc35afe96fc48cc8d69e434549f40b593835fff0d47d88d14acca040a1022100fd1590dd13fd629194aacfc086fede12038889c9e6bb3fb87676a201291d4fa0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_aws-s3-explorer-amazon-web-services-s3-explorer-detect.yaml`](../../pocs/2025/2025_aws-s3-explorer-amazon-web-services-s3-explorer-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aws/aws-s3-explorer.yaml
- https://github.com/BioDepot/aws-s3-explorer
- https://github.com/Authress-Engineering/aws-s3-explorer
- https://aws.amazon.com/s3/features/storage-browser/
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-browser.html
- https://s3browser.com/
- https://github.com/jupierce/aws-s3-web-browser-file-listing
- https://ui.docs.amplify.aws/react/connected-components/storage/storage-browser
- https://cadcat.s3.amazonaws.com/index.html
- https://data.openei.org/s3_viewer
- https://aws.amazon.com/blogs/aws/connect-users-to-data-through-your-apps-with-storage-browser-for-amazon-s3/
