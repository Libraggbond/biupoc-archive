---
title: 'azure-keyvault-cert-transparency-missing: Missing Certificate Transparency in Azure Key Vaults'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure Key Vault
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/keyvault/azure-keyvault-cert-transparency-missing.yaml
biupoc_url: https://poc.biu.life/ti/ng9csp68lz5Rq5cRfSXNxoczSyL-ETN1xnigTYAPRr0kAkrvBKHq1xsoSkfwxChKpmaxDnXtN7KOmTsh2LdSWGk023edaRqetOhAAve5pOf2DGT0E0CcQ2wUjriqz-Z-IY2krA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/azure/azure-keyvault-cert-transparency-missing.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/Azure/azure-policy/issues/1531
- https://www.binadox.com/blog/binadox-article-enable-certificate-transparency/
- https://learn.microsoft.com/en-us/azure/key-vault/certificates/secure-certificates
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/KeyVault/
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
---

# azure-keyvault-cert-transparency-missing: Missing Certificate Transparency in Azure Key Vaults

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ng9csp68lz5Rq5cRfSXNxoczSyL-ETN1xnigTYAPRr0kAkrvBKHq1xsoSkfwxChKpmaxDnXtN7KOmTsh2LdSWGk023edaRqetOhAAve5pOf2DGT0E0CcQ2wUjriqz-Z-IY2krA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure Key Vault
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Certificate Transparency feature is enabled for all Azure Key Vault SSL/TLS certificates to adhere to web security best practices. Certificate Transparency (CT) is a new Internet standard that helps to make the Transport Layer Security (TLS) ecosystem publicly auditable.

## PoC

```yaml
id: azure-keyvault-cert-transparency-missing
info:
  name: Missing Certificate Transparency in Azure Key Vaults
  author: princechaddha
  severity: medium
  description: |
    Ensure that Certificate Transparency feature is enabled for all Azure Key Vault SSL/TLS certificates to adhere to web security best practices. Certificate Transparency (CT) is a new Internet standard that helps to make the Transport Layer Security (TLS) ecosystem publicly auditable.
  impact: |
    Without Certificate Transparency, domain owners are unaware of certificates issued to their domain unless directly requested, compromising transparency and security.
  remediation: |
    Enable Certificate Transparency for all Azure Key Vault SSL/TLS certificates through the Azure portal or Azure CLI to meet the standards enforced by the Certification Authority Browser Forum (CA/Browser Forum).
  reference:
    - https://docs.microsoft.com/en-us/azure/key-vault/certificates/how-to-enable-certificate-transparency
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
      az keyvault certificate show --id $certificateId --query 'policy.issuerParameters.certificateTransparency' --output json

    matchers:
      - type: word
        words:
          - 'false'

    extractors:
      - type: dsl
        dsl:
          - 'vaultName + " SSL/TLS certificate " + certificateId + " does not have Certificate Transparency enabled"'
# digest: 4b0a0048304602210084865a32dc75db7bd30f7a9264d51271cdfff4d71186ddb3b250413cc97d4a23022100aa90bf74c105ca8aaf74a002aaa94058d4590b53ff443491c49cc3206bc5bddb:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-keyvault-cert-transparency-missing-missing-certificate-transparency-in-azure-key-vau.yaml`](../../pocs/2025/2025_azure-keyvault-cert-transparency-missing-missing-certificate-transparency-in-azure-key-vau.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/keyvault/azure-keyvault-cert-transparency-missing.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/azure/azure-keyvault-cert-transparency-missing.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/Azure/azure-policy/issues/1531
- https://www.binadox.com/blog/binadox-article-enable-certificate-transparency/
- https://learn.microsoft.com/en-us/azure/key-vault/certificates/secure-certificates
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/KeyVault/
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
