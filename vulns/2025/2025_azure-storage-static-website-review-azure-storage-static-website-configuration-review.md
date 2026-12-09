---
title: 'azure-storage-static-website-review: Azure Storage Static Website Configuration Review'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure Storage Static Website Review
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-storage-static-website-review.yaml
biupoc_url: https://poc.biu.life/ti/N9-ZtbDGvyN2sW1DR0jueJtNzaeQPkf4hHFrNbUdK32r4Uhh1p489T3RrFriB0-kogC0a00hnnsZKijaCapdeSjUP_wEcmaWWkxfCCBlOLzV-0YOzL_cT2ND
references:
- https://www.binadox.com/blog/binadox-article-review-static-website-configuration/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-storage-static-website-review.yaml
- https://learn.microsoft.com/en-us/azure/storage/blobs/storage-blob-static-website
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://medium.com/@labossiere01/static-website-hosting-on-azure-1c4a8875ecae
- https://dev.to/goodnessoj/deploying-a-static-website-on-azure-using-blob-storage-54ho
- https://www.blueboxes.co.uk/static-sites-on-azure-storage-vs-azure-static-web-apps
- https://stackoverflow.com/questions/56077468/azure-storage-static-website-access-permissions
- https://chrisreddington.com/blog/static-web-apps-vs-storage-account-static-sites/
---

# azure-storage-static-website-review: Azure Storage Static Website Configuration Review

> 数据来源：[BiuPoC](https://poc.biu.life/ti/N9-ZtbDGvyN2sW1DR0jueJtNzaeQPkf4hHFrNbUdK32r4Uhh1p489T3RrFriB0-kogC0a00hnnsZKijaCapdeSjUP_wEcmaWWkxfCCBlOLzV-0YOzL_cT2ND) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure Storage Static Website Review
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that all the Microsoft Azure Storage accounts configured to host static websites are regularly reviewed for security and compliance purposes. Upon enabling this rule on your Cloud Conformity console, you must specify the storage account or the list of storage accounts that are expected to host static content (HTML, CSS, JavaScript, and image files).

## PoC

```yaml
id: azure-storage-static-website-review
info:
  name: Azure Storage Static Website Configuration Review
  author: princechaddha
  severity: medium
  description: |
    Ensure that all the Microsoft Azure Storage accounts configured to host static websites are regularly reviewed for security and compliance purposes. Upon enabling this rule on your Cloud Conformity console, you must specify the storage account or the list of storage accounts that are expected to host static content (HTML, CSS, JavaScript, and image files).
  impact: |
    Failing to review storage accounts hosting static websites can lead to potential security risks and non-compliance with data handling standards.
  remediation: |
    Regularly review your Azure Storage accounts that host static websites and ensure they comply with security and data protection standards.
  reference:
    - https://docs.microsoft.com/en-us/azure/storage/blobs/storage-blob-static-website
  tags: cloud,devops,azure,microsoft,storage-account,azure-cloud-config

flow: |
  code(1);
  for (let accountData of iterate(template.accountList)) {
    accountData = JSON.parse(accountData);
    set("name", accountData.Name);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az storage account list --query '[*].{"Name":name}'

    extractors:
      - type: json
        name: accountList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az storage blob service-properties show --account-name "$name" --query 'staticWebsite.enabled'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'true'

    extractors:
      - type: dsl
        dsl:
          - 'name + " is configured to host static websites"'
# digest: 4b0a00483046022100c3d64734e30f3a30c17a43790cf744f19f44e1028c933c8d5d86d2aeb3be3fc70221008863ddfecdf39a9ac4ae639a682f6b260c2e1cdd3bdb0266c2c3555971f2e41f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-storage-static-website-review-azure-storage-static-website-configuration-review.yaml`](../../pocs/2025/2025_azure-storage-static-website-review-azure-storage-static-website-configuration-review.yaml)


## 参考链接

- https://www.binadox.com/blog/binadox-article-review-static-website-configuration/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-storage-static-website-review.yaml
- https://learn.microsoft.com/en-us/azure/storage/blobs/storage-blob-static-website
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://medium.com/@labossiere01/static-website-hosting-on-azure-1c4a8875ecae
- https://dev.to/goodnessoj/deploying-a-static-website-on-azure-using-blob-storage-54ho
- https://www.blueboxes.co.uk/static-sites-on-azure-storage-vs-azure-static-web-apps
- https://stackoverflow.com/questions/56077468/azure-storage-static-website-access-permissions
- https://chrisreddington.com/blog/static-web-apps-vs-storage-account-static-sites/
