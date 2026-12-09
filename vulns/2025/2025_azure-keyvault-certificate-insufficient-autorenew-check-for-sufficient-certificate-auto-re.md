---
title: 'azure-keyvault-certificate-insufficient-autorenew: Check for Sufficient Certificate Auto-Renewal Period'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: azure key vault
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/keyvault/azure-keyvault-certificate-insufficient-autorenew.yaml
biupoc_url: https://poc.biu.life/ti/xK6CFOnuIUONp5q-sZh1xmMeJo1Elma3zc1-DumzlQgO1aLN3k6NWc76d-jNpXUk3nMcBVO9svV7jO32n9428ic57MSaqOAHpHof-TxeAVZyGGyghMB812X3cUTDgCTYEr4rHQI3rGbhug
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/keyvault/azure-keyvault-certificate-insufficient-autorenew.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/KeyVault/sufficient-auto-renewal-period.html
- https://kunaldaskd.medium.com/azure-best-practices-11dcb87d9d84
- https://learn.microsoft.com/en-us/azure/key-vault/certificates/overview-renew-certificate
- https://docs.azure.cn/en-us/key-vault/certificates/tutorial-rotate-certificates
---

# azure-keyvault-certificate-insufficient-autorenew: Check for Sufficient Certificate Auto-Renewal Period

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xK6CFOnuIUONp5q-sZh1xmMeJo1Elma3zc1-DumzlQgO1aLN3k6NWc76d-jNpXUk3nMcBVO9svV7jO32n9428ic57MSaqOAHpHof-TxeAVZyGGyghMB812X3cUTDgCTYEr4rHQI3rGbhug) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：azure key vault
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Microsoft Azure Key Vault SSL certificates have a sufficient auto-renewal period configured for security and compliance purposes. This period indicates the amount of time (number of days) before SSL certificate expiration, when the renewal process is automatically triggered.

## PoC

```yaml
id: azure-keyvault-certificate-insufficient-autorenew
info:
  name: Check for Sufficient Certificate Auto-Renewal Period
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Microsoft Azure Key Vault SSL certificates have a sufficient auto-renewal period configured for security and compliance purposes. This period indicates the amount of time (number of days) before SSL certificate expiration, when the renewal process is automatically triggered.
  impact: |
    If the auto-renewal period is too short, there might not be enough time to address issues if the renewal process fails, leading to potential service disruption or security vulnerabilities.
  remediation: |
    Configure SSL certificates within Azure Key Vaults to have an auto-renewal period that aligns with your organization's security and compliance requirements to ensure timely and effective renewal.
  reference:
    - https://docs.microsoft.com/en-us/azure/key-vault/certificates/about-certificates
  tags: cloud,devops,azure,microsoft,keyvault,azure-cloud-config

flow: |
  code(1);
  for (let VaultData of iterate(template.vaultNames)) {
    set("vaultName", VaultData);
    code(2);
    for (let CertificateData of iterate(template.certificateIDs)) {
      set("certificateID", CertificateData);
      code(3);
    }
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az keyvault list --query '[*].name' --output json

    extractors:
      - type: json
        name: vaultNames
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az keyvault certificate list --vault-name $vaultName --query '[?(attributes.enabled==`true`)].id' --output json

    extractors:
      - type: json
        name: certificateIDs
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az keyvault certificate show --id $certificateID --query 'policy.lifetimeActions[*].trigger.daysBeforeExpiry' --output json

    matchers:
      - type: dsl
        dsl:
          - compare_versions(certificateIDnum, concat("< ", 30))

    extractors:
      - type: json
        name: certificateIDnum
        internal: true
        json:
          - '.[]'

      - type: dsl
        dsl:
          - 'vaultName + " certificate ID " + certificateID + " has insufficient auto-renewal period"'
# digest: 4a0a0047304502203f537822526740486977bddcb78f795fa0e45b5285719b0778a8891e76b4ed8f022100904de83bf05f242cf431f24b545d31a1368530b91fd31c323b674ee778e5440e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-keyvault-certificate-insufficient-autorenew-check-for-sufficient-certificate-auto-re.yaml`](../../pocs/2025/2025_azure-keyvault-certificate-insufficient-autorenew-check-for-sufficient-certificate-auto-re.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/keyvault/azure-keyvault-certificate-insufficient-autorenew.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/KeyVault/sufficient-auto-renewal-period.html
- https://kunaldaskd.medium.com/azure-best-practices-11dcb87d9d84
- https://learn.microsoft.com/en-us/azure/key-vault/certificates/overview-renew-certificate
- https://docs.azure.cn/en-us/key-vault/certificates/tutorial-rotate-certificates
