---
title: 'azure-keyvault-ssl-autorenewal-missing: Missing SSL Certificate Auto-Renewal in Azure Key Vaults'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure Key Vault
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/keyvault/azure-keyvault-ssl-autorenewal-missing.yaml
biupoc_url: https://poc.biu.life/ti/OIMLOvDhA2tNo305z1MxSD1FiZAIGmnGYAdEiMpXgXVE5I4Sq0NVOGrkITh82w5ODa5qDiUo1PBTilX0YrfXpFzH7S_u0qc4ASbzku2IPAiG0WMOew0ZD0lOyQ0ld9k7asSRC-fa_LFj2pY
references:
- https://projectdiscovery.io/blog/azure-config-review-with-nuclei
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/key-vault/certificates/overview-renew-certificate
- https://avd.aquasec.com/misconfig/azure/key-vaults/ssl-certificate-auto-renewal/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/KeyVault/enable-certificate-auto-renewal.html
- https://oneuptime.com/blog/post/2026-02-16-how-to-set-up-azure-key-vault-certificate-auto-renewal-with-digicert-and-globalsign-integration/view
- https://wragg.io/automating-ssl-certificate-renewal-in-azure/
- https://learn.microsoft.com/en-us/azure/key-vault/certificates/tutorial-rotate-certificates
---

# azure-keyvault-ssl-autorenewal-missing: Missing SSL Certificate Auto-Renewal in Azure Key Vaults

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OIMLOvDhA2tNo305z1MxSD1FiZAIGmnGYAdEiMpXgXVE5I4Sq0NVOGrkITh82w5ODa5qDiUo1PBTilX0YrfXpFzH7S_u0qc4ASbzku2IPAiG0WMOew0ZD0lOyQ0ld9k7asSRC-fa_LFj2pY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure Key Vault
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Microsoft Azure Key Vault service can renew your SSL certificates automatically to prevent application or service outages, credential leaks, or process violations that can disrupt your business. Ensure that your SSL certificates in Azure Key Vaults are set to auto-renew.

## PoC

```yaml
id: azure-keyvault-ssl-autorenewal-missing
info:
  name: Missing SSL Certificate Auto-Renewal in Azure Key Vaults
  author: princechaddha
  severity: high
  description: |
    Microsoft Azure Key Vault service can renew your SSL certificates automatically to prevent application or service outages, credential leaks, or process violations that can disrupt your business. Ensure that your SSL certificates in Azure Key Vaults are set to auto-renew.
  impact: |
    Not enabling auto-renewal for SSL certificates can lead to expired certificates, potentially causing outages and security risks.
  remediation: |
    Configure SSL certificates in Azure Key Vaults to automatically renew by setting the correct policies in the Azure portal or through Azure CLI.
  reference:
    - https://docs.microsoft.com/en-us/azure/key-vault/certificates/how-to-renew-certificate
  tags: cloud,devops,azure,microsoft,keyvault,azure-cloud-config

flow: |
  code(1);
  for (let KeyVaultName of iterate(template.keyVaultNames)) {
    set("vaultName", KeyVaultName)
    code(2);
    for (let CertificateId of iterate(template.certificateIds)) {
      set("certificateId", CertificateId)
      code(3)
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
        name: keyVaultNames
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
        name: certificateIds
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az keyvault certificate show --id $certificateId --query 'policy.lifetimeActions[*].action.actionType' --output json

    matchers:
      - type: word
        words:
          - '"EmailContacts"'

    extractors:
      - type: dsl
        dsl:
          - 'vaultName + " SSL certificate " + certificateId + " does not have auto-renewal enabled"'
# digest: 490a0046304402205274191a83b2edc77c52e0de27ca279e7d55fa404864355e91a5ade7bc57da87022049fde2dacb979bebf7044dac0a369f61e16120dc51128bca81d57f9e7ee578fb:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-keyvault-ssl-autorenewal-missing-missing-ssl-certificate-auto-renewal-in-azure-key-v.yaml`](../../pocs/2025/2025_azure-keyvault-ssl-autorenewal-missing-missing-ssl-certificate-auto-renewal-in-azure-key-v.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/keyvault/azure-keyvault-ssl-autorenewal-missing.yaml
- https://projectdiscovery.io/blog/azure-config-review-with-nuclei
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/key-vault/certificates/overview-renew-certificate
- https://avd.aquasec.com/misconfig/azure/key-vaults/ssl-certificate-auto-renewal/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/KeyVault/enable-certificate-auto-renewal.html
- https://oneuptime.com/blog/post/2026-02-16-how-to-set-up-azure-key-vault-certificate-auto-renewal-with-digicert-and-globalsign-integration/view
- https://wragg.io/automating-ssl-certificate-renewal-in-azure/
- https://learn.microsoft.com/en-us/azure/key-vault/certificates/tutorial-rotate-certificates
