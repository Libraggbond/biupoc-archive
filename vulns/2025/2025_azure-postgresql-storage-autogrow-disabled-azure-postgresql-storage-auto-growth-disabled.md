---
title: 'azure-postgresql-storage-autogrow-disabled: Azure PostgreSQL Storage Auto-Growth Disabled'
cve: ''
severity: 高危
type: ''
vendor: postgresql
product: Azure PostgreSQL
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/postgresql/azure-postgresql-storage-autogrow-disabled.yaml
biupoc_url: https://poc.biu.life/ti/mqTHNLO_qpJEHfzpfo19p65P2r1uRNnOxnkBVsqZnF6ahKMhseBzbcnnthOiaPKrEXyPUxZ04b9bw5bP2_t3mGDjKg_--Pq2Pj63c1Zn-OrheLtGpDYsBLLP9d-rT5oe
references:
- https://learn.microsoft.com/en-us/azure/postgresql/scale/how-to-auto-grow-storage
- https://learn.microsoft.com/en-us/answers/questions/2224796/azure-database-for-postgresql-flexible-server-with
- https://github.com/Azure/azure-cli/issues/33205
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/PostgreSQL/enable-storage-auto-growth.html
- https://techcommunity.microsoft.com/blog/azuredbsupport/azure-postgresql-lesson-learned-2-fixing-read-only-mode-storage-threshold-explai/4464751
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://www.binadox.com/blog/binadox-article-enable-storage-auto-growth/
- https://learn.microsoft.com/en-us/azure/postgresql/flexible-server/how-to-auto-grow-storage
- https://techcommunity.microsoft.com/blog/adforpostgresql/storage-autogrow-and-online-disk-scaling-in-azure-postgresql-flexible-server---g/3868491
---

# azure-postgresql-storage-autogrow-disabled: Azure PostgreSQL Storage Auto-Growth Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mqTHNLO_qpJEHfzpfo19p65P2r1uRNnOxnkBVsqZnF6ahKMhseBzbcnnthOiaPKrEXyPUxZ04b9bw5bP2_t3mGDjKg_--Pq2Pj63c1Zn-OrheLtGpDYsBLLP9d-rT5oe) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure PostgreSQL
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Storage Auto-Growth feature is enabled for your production Azure PostgreSQL database servers. Storage auto-growth prevents your PostgreSQL servers from running out of storage and becoming read-only.

## PoC

```yaml
id: azure-postgresql-storage-autogrow-disabled
info:
  name: Azure PostgreSQL Storage Auto-Growth Disabled
  author: princechaddha
  severity: high
  description: |
    Ensure that Storage Auto-Growth feature is enabled for your production Azure PostgreSQL database servers. Storage auto-growth prevents your PostgreSQL servers from running out of storage and becoming read-only.
  impact: |
    Failing to enable Storage Auto-Growth can lead to PostgreSQL servers running out of space, becoming read-only, and disrupting database services.
  remediation: |
    Enable the Storage Auto-Growth feature on your Azure PostgreSQL servers to prevent potential disruptions and ensure continuous database operation.
  reference:
    - https://docs.microsoft.com/en-us/azure/postgresql/concepts-storage
  tags: cloud,devops,azure,microsoft,postgresql,azure-cloud-config

flow: |
  code(1);
  for (let ServerData of iterate(template.serverList)) {
    ServerData = JSON.parse(ServerData);
    set("name", ServerData.Name);
    set("resourceGroup", ServerData.ResourceGroup);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az postgres server list --output json --query '[*].{"Name":name,"ResourceGroup":resourceGroup}'

    extractors:
      - type: json
        name: serverList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az postgres server show --name "$name" --resource-group "$resourceGroup" --output json --query 'storageProfile.storageAutogrow'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"Disabled"'

    extractors:
      - type: dsl
        dsl:
          - 'name + " in " + resourceGroup + " has Storage Auto-Growth disabled"'
# digest: 4b0a00483046022100c1fcb96d6048283e8a271c2bc21e249a8cc130f21a9f42e04043cd423aa6cebc022100c5465023d90658dcc6cd4fe607e1cb9c1ce27b3daa21d451f4a8a4428da5a976:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-postgresql-storage-autogrow-disabled-azure-postgresql-storage-auto-growth-disabled.yaml`](../../pocs/2025/2025_azure-postgresql-storage-autogrow-disabled-azure-postgresql-storage-auto-growth-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/postgresql/azure-postgresql-storage-autogrow-disabled.yaml
- https://learn.microsoft.com/en-us/azure/postgresql/scale/how-to-auto-grow-storage
- https://learn.microsoft.com/en-us/answers/questions/2224796/azure-database-for-postgresql-flexible-server-with
- https://github.com/Azure/azure-cli/issues/33205
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/PostgreSQL/enable-storage-auto-growth.html
- https://techcommunity.microsoft.com/blog/azuredbsupport/azure-postgresql-lesson-learned-2-fixing-read-only-mode-storage-threshold-explai/4464751
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://www.binadox.com/blog/binadox-article-enable-storage-auto-growth/
- https://learn.microsoft.com/en-us/azure/postgresql/flexible-server/how-to-auto-grow-storage
- https://techcommunity.microsoft.com/blog/adforpostgresql/storage-autogrow-and-online-disk-scaling-in-azure-postgresql-flexible-server---g/3868491
