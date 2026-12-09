---
title: 'vault-unsealed-unauth: HashiCorp Vault API - Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: HashiCorp Vault API
published: '2025-08-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/KjZ71LZo6vrwBzJn0-OhI8S0oMC0yhthsnBEppuc_SueHXsoBB6-UyYeTO2Z_UPdB5APQbGjZdm6tAnbg47CdpzwGZ1kuCDHvA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/vault-unsealed-unauth.yaml
- https://projectdiscovery.io/blog/hacktober-2025-nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.0
- https://cve.imfht.com/poc_detail/59ca21806a89d9688626abeadf6dc7a13ed840df
- https://github.com/projectdiscovery/nuclei-templates/pull/13660
- https://developer.hashicorp.com/vault/api-docs/system/unseal
- https://github.com/CarlosG13/HashiCorp-Vault---Unauthenticated-Memory-Secrets-Extraction
---

# vault-unsealed-unauth: HashiCorp Vault API - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KjZ71LZo6vrwBzJn0-OhI8S0oMC0yhthsnBEppuc_SueHXsoBB6-UyYeTO2Z_UPdB5APQbGjZdm6tAnbg47CdpzwGZ1kuCDHvA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：HashiCorp Vault API
- **收录日期**：2025-08-01
- **PoC 状态**：Not yet public

## 描述

Detects a publicly accessible HashiCorp Vault API instance that is unsealed and responding without authentication. This critical misconfiguration can expose sensitive secrets and enable privilege escalation or lateral movement.

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/vault-unsealed-unauth.yaml
- https://projectdiscovery.io/blog/hacktober-2025-nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.0
- https://cve.imfht.com/poc_detail/59ca21806a89d9688626abeadf6dc7a13ed840df
- https://github.com/projectdiscovery/nuclei-templates/pull/13660
- https://developer.hashicorp.com/vault/api-docs/system/unseal
- https://github.com/CarlosG13/HashiCorp-Vault---Unauthenticated-Memory-Secrets-Extraction
