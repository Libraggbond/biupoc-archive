---
title: 'azure-sql-mi-tls-version-outdated: Azure SQL Managed Instance TLS Version Not Latest'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure SQL MI
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/sql/azure-sql-mi-tls-version-outdated.yaml
biupoc_url: https://poc.biu.life/ti/JW-gETjen_WUaLKSmlqqbQngAjWH81u09raUgUpzz10Qa9KAIWULbx_gmL4R7FB7P4dANZv1FFkOBFgvFWfG7KUBXcG2EM16uo1o6vaPfnbU4UWLUn5QxXWHepB8k87Qu7uJ-w0
references:
- https://learn.microsoft.com/en-us/azure/azure-sql/managed-instance/minimal-tls-version-configure?view=azuresql
- https://techcommunity.microsoft.com/blog/azuresqlblog/azure-sql-is-retiring-the-%E2%80%9Cno-minimum-tls%E2%80%9D-mintls-none-configuration/4508933
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://www.azadvertizer.net/azpolicyadvertizer/Deny-SqlMi-minTLS.html
- https://learn.microsoft.com/en-us/answers/questions/2279505/azure-sql-managed-instance-tls-version-check
- https://github.com/MicrosoftDocs/sql-docs/blob/live/azure-sql/managed-instance/minimal-tls-version-configure.md
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Sql/db-minimum-tls-version-check.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://techcommunity.microsoft.com/blog/azuresqlblog/preparing-for-the-deprecation-of-tls-1-0-and-1-1-in-azure-databases/4426512
- https://www.azadvertizer.net/azpolicyadvertizer/a8793640-60f7-487c-b5c3-1d37215905c4.html
---

# azure-sql-mi-tls-version-outdated: Azure SQL Managed Instance TLS Version Not Latest

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JW-gETjen_WUaLKSmlqqbQngAjWH81u09raUgUpzz10Qa9KAIWULbx_gmL4R7FB7P4dANZv1FFkOBFgvFWfG7KUBXcG2EM16uo1o6vaPfnbU4UWLUn5QxXWHepB8k87Qu7uJ-w0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure SQL MI
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Microsoft Azure SQL managed instances are using the latest supported version of the TLS protocol (i.e. TLS 1.2) for inbound connections in order to enhance security by providing stronger encryption, protecting data integrity, reducing vulnerabilities to cyber attacks, and maintaining compatibility with modern browsers.

## PoC

```yaml
id: azure-sql-mi-tls-version-outdated
info:
  name: Azure SQL Managed Instance TLS Version Not Latest
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Microsoft Azure SQL managed instances are using the latest supported version of the TLS protocol (i.e. TLS 1.2) for inbound connections in order to enhance security by providing stronger encryption, protecting data integrity, reducing vulnerabilities to cyber attacks, and maintaining compatibility with modern browsers.
  impact: |
    Not using the latest supported version of TLS may lead to reduced security levels, making the SQL managed instances vulnerable to newer types of cyber attacks.
  remediation: |
    Update the TLS configuration of your Azure SQL managed instances to use TLS 1.2, ensuring enhanced security and compliance with industry best practices.
  reference:
    - https://docs.microsoft.com/en-us/azure/azure-sql/managed-instance/transact-sql-tls-configuration
  tags: cloud,devops,azure,microsoft,azure-sql,azure-cloud-config

flow: |
  code(1);
  for (let InstanceData of iterate(template.instanceList)) {
    set("ids", InstanceData);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az sql mi list --query '[*].{"id":id}'

    extractors:
      - type: json
        name: instanceList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az sql mi show --ids "$ids" --query 'minimalTlsVersion'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "1."

      - type: word
        words:
          - '"1.2"'
        negative: true

    extractors:
      - type: dsl
        dsl:
          - 'ids + " does not use TLS 1.2"'
# digest: 4a0a004730450220469f6a806bfbfc7e5bac04f55dc65a7c0be5d5bb523ac09115e85f353e567364022100af40ec3853c17b226c7346a163b22ddcde1c03e9a5960ea58ad68c81b35a103f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-sql-mi-tls-version-outdated-azure-sql-managed-instance-tls-version-not-latest.yaml`](../../pocs/2025/2025_azure-sql-mi-tls-version-outdated-azure-sql-managed-instance-tls-version-not-latest.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/sql/azure-sql-mi-tls-version-outdated.yaml
- https://learn.microsoft.com/en-us/azure/azure-sql/managed-instance/minimal-tls-version-configure?view=azuresql
- https://techcommunity.microsoft.com/blog/azuresqlblog/azure-sql-is-retiring-the-%E2%80%9Cno-minimum-tls%E2%80%9D-mintls-none-configuration/4508933
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://www.azadvertizer.net/azpolicyadvertizer/Deny-SqlMi-minTLS.html
- https://learn.microsoft.com/en-us/answers/questions/2279505/azure-sql-managed-instance-tls-version-check
- https://github.com/MicrosoftDocs/sql-docs/blob/live/azure-sql/managed-instance/minimal-tls-version-configure.md
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Sql/db-minimum-tls-version-check.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://techcommunity.microsoft.com/blog/azuresqlblog/preparing-for-the-deprecation-of-tls-1-0-and-1-1-in-azure-databases/4426512
- https://www.azadvertizer.net/azpolicyadvertizer/a8793640-60f7-487c-b5c3-1d37215905c4.html
