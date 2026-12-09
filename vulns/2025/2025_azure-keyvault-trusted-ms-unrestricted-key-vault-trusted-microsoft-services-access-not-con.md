---
title: 'azure-keyvault-trusted-ms-unrestricted: Key Vault Trusted Microsoft Services Access Not Configured'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: azure key vault trusted ms
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/keyvault/azure-keyvault-trusted-ms-unrestricted.yaml
biupoc_url: https://poc.biu.life/ti/b0kdJABAD7gdOsabsRORNFzekm0Fz4tdUFryDh9ra01zaUAjgFpjPGS9z8LKJjneQuXvqpplrPRfbyItEatlKF60gua7lWAgoq0uJVK33NI-GFlkOIxapcQa8gcUckfYUcPVhU24xSiYOTTFRdE
references:
- https://learn.microsoft.com/en-us/azure/key-vault/general/network-security
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/KeyVault/enable-trusted-microsoft-services.html
- https://learn.microsoft.com/en-us/azure/key-vault/general/troubleshooting-access-issues
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://www.reddit.com/r/MicrosoftFabric/comments/1i09tb1/whitelisting_fabric_into_key_vault_and_trusted/
- https://learn.microsoft.com/en-sg/answers/questions/1922724/azure-keyvault-firewall-not-working-as-expected-fo
- https://oneuptime.com/blog/post/2026-02-16-how-to-troubleshoot-azure-key-vault-403-forbidden-errors-caused-by-firewall-and-access-policy-misconfigurations/view
---

# azure-keyvault-trusted-ms-unrestricted: Key Vault Trusted Microsoft Services Access Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/b0kdJABAD7gdOsabsRORNFzekm0Fz4tdUFryDh9ra01zaUAjgFpjPGS9z8LKJjneQuXvqpplrPRfbyItEatlKF60gua7lWAgoq0uJVK33NI-GFlkOIxapcQa8gcUckfYUcPVhU24xSiYOTTFRdE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：azure key vault trusted ms
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that "Allow trusted Microsoft services to bypass this firewall" exception is enabled within your Azure Key Vault network firewall configuration settings in order to grant vault access to trusted Azure cloud services. The trusted Microsoft services must also be given explicit permissions within the access policies associated with the Key Vault.

## PoC

```yaml
id: azure-keyvault-trusted-ms-unrestricted
info:
  name: Key Vault Trusted Microsoft Services Access Not Configured
  author: princechaddha
  severity: medium
  description: |
    Ensure that "Allow trusted Microsoft services to bypass this firewall" exception is enabled within your Azure Key Vault network firewall configuration settings in order to grant vault access to trusted Azure cloud services. The trusted Microsoft services must also be given explicit permissions within the access policies associated with the Key Vault.
  impact: |
    If trusted Microsoft services cannot bypass the firewall, it could prevent essential services from accessing Key Vault, impacting functionality and integration within Azure.
  remediation: |
    Enable the "Allow trusted Microsoft services to bypass this firewall" setting in your Key Vault network configuration to allow trusted services access.
  reference:
    - https://docs.microsoft.com/en-us/azure/key-vault/general/network-security
  tags: cloud,devops,azure,microsoft,keyvault,azure-cloud-config

flow: |
  code(1);
  for (let VaultData of iterate(template.vaultNames)) {
    set("vaultName", VaultData)
    code(2)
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
      az keyvault show --name $vaultName --query 'properties.networkAcls.bypass' --output json

    matchers:
      - type: word
        words:
          - '"None"'

    extractors:
      - type: dsl
        dsl:
          - 'vaultName + " does not allow trusted Microsoft services to bypass the firewall"'
# digest: 4a0a00473045022100be9bafb76fe2fdbe8a3f75560809d6660b194208a7244b5d28e77a80c3eb6daa02200116a892799d1463defc884c12c32916ccab8dccfae2d52b512582e4af067daa:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-keyvault-trusted-ms-unrestricted-key-vault-trusted-microsoft-services-access-not-con.yaml`](../../pocs/2025/2025_azure-keyvault-trusted-ms-unrestricted-key-vault-trusted-microsoft-services-access-not-con.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/keyvault/azure-keyvault-trusted-ms-unrestricted.yaml
- https://learn.microsoft.com/en-us/azure/key-vault/general/network-security
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/KeyVault/enable-trusted-microsoft-services.html
- https://learn.microsoft.com/en-us/azure/key-vault/general/troubleshooting-access-issues
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://www.reddit.com/r/MicrosoftFabric/comments/1i09tb1/whitelisting_fabric_into_key_vault_and_trusted/
- https://learn.microsoft.com/en-sg/answers/questions/1922724/azure-keyvault-firewall-not-working-as-expected-fo
- https://oneuptime.com/blog/post/2026-02-16-how-to-troubleshoot-azure-key-vault-403-forbidden-errors-caused-by-firewall-and-access-policy-misconfigurations/view
