---
title: 'gcs-bucket-listing: Google Cloud Storage - Public Bucket Listing'
cve: ''
severity: ''
type: ''
vendor: ''
product: Google Cloud Storage
published: '2026-01-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/google/gcs-bucket-listing.yaml
biupoc_url: https://poc.biu.life/ti/iJbljOhWWlLokp9s1YTDS_EvPwO0IRR7rhAxdGdYlXBrC1kY67gCpYgBpA6S5CLHvAtNN8-a_anBclSXdc4TjZQFCyJhb19F7kKPKsmheBhR
references:
- https://github.com/ishvad/gcs-bucket-listing
- https://docs.cloud.google.com/storage/docs/listing-buckets
- https://medium.com/vortex-cloud/securing-gcs-buckets-disable-directory-listing-642a6a53b53e
- https://docs.cloud.google.com/storage/docs/access-control/making-data-public
- https://haxoris.com/haxoris-wiki/cloud-vulnerabilities/gcp/gcs-public-buckets
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.6
- https://serverfault.com/questions/1127089/are-files-in-a-public-gcs-bucket-discoverable
- https://stackoverflow.com/questions/14371376/how-to-make-many-files-public-in-google-cloud-storage
---

# gcs-bucket-listing: Google Cloud Storage - Public Bucket Listing

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iJbljOhWWlLokp9s1YTDS_EvPwO0IRR7rhAxdGdYlXBrC1kY67gCpYgBpA6S5CLHvAtNN8-a_anBclSXdc4TjZQFCyJhb19F7kKPKsmheBhR) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：Google Cloud Storage
- **收录日期**：2026-01-08
- **PoC 状态**：Public

## 描述

Detected Google Cloud Storage bucket was publicly accessible and allows listing of objects, potentially exposing sensitive files.

## PoC

```yaml
id: gcs-bucket-listing

info:
  name: Google Cloud Storage - Public Bucket Listing
  author: 0x_Akoko
  severity: unknown
  description: |
    Detected Google Cloud Storage bucket was publicly accessible and allows listing of objects, potentially exposing sensitive files.
  reference:
    - https://cloud.google.com/storage/docs/public-access-prevention
  metadata:
    verified: true
    max-request: 1
    shodan-query: "storage.googleapis.com"
  tags: exposure,gcs,google,cloud,bucket,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_all(body, "ListBucketResult", "<Contents>", "<Generation>")'
        condition: and
# digest: 4a0a0047304502210092a3adcf783804e5ab807e064d610c6b38e57c7bbfb42759b2f96f18de67b38a02201161afa985ffc55524e0e2cf0878ecdcbcf1bb4189a2596faf198e181e5175e6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_gcs-bucket-listing-google-cloud-storage-public-bucket-listing.yaml`](../../pocs/2026/2026_gcs-bucket-listing-google-cloud-storage-public-bucket-listing.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/google/gcs-bucket-listing.yaml
- https://github.com/ishvad/gcs-bucket-listing
- https://docs.cloud.google.com/storage/docs/listing-buckets
- https://medium.com/vortex-cloud/securing-gcs-buckets-disable-directory-listing-642a6a53b53e
- https://docs.cloud.google.com/storage/docs/access-control/making-data-public
- https://haxoris.com/haxoris-wiki/cloud-vulnerabilities/gcp/gcs-public-buckets
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.6
- https://serverfault.com/questions/1127089/are-files-in-a-public-gcs-bucket-discoverable
- https://stackoverflow.com/questions/14371376/how-to-make-many-files-public-in-google-cloud-storage
