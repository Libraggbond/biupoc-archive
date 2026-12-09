---
title: HashiCorp Vault 日志信息泄露漏洞
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: ''
product: HashiCorp Vault
published: '2024-02-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NJu1qjasgzk62vfbEqeCbHdcaCi3WzhIBKS0BI_I6VGqgRFWGn56Sh1lHU4yKyFauhZORbo0Lc0T2a1R3nDQYAsUAg
references:
- https://www.yisu.com/cve/53962.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-53538
- https://discuss.hashicorp.com/t/potentially-sensitive-data-is-printed-to-the-vault-logs/33775
- https://www.nsfocus.net/vulndb/97012
- https://cve.circl.lu/cve/CVE-2020-13223
- https://cve.imfht.com/detail/CVE-2020-13223
- https://cve.imfht.com/detail/CVE-2021-32074
- https://www.sentinelone.com/vulnerability-database/cve-2025-4166/
- https://discuss.hashicorp.com/t/hcsec-2025-09-vault-may-expose-sensitive-information-in-error-logs-when-processing-malformed-data-with-the-kv-v2-plugin/74717
- https://www.hashicorp.com/en/products/vault
- https://es.tradingview.com/news/panews:cafa07935acdf:0/
---

# HashiCorp Vault 日志信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NJu1qjasgzk62vfbEqeCbHdcaCi3WzhIBKS0BI_I6VGqgRFWGn56Sh1lHU4yKyFauhZORbo0Lc0T2a1R3nDQYAsUAg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：HashiCorp Vault
- **收录日期**：2024-02-02
- **PoC 状态**：Not yet public

## 描述

HashiCorp Vault是美国HashiCorp公司的一款私钥访问管理工具。 HashiCorp Vault和Vault Enterprise存在日志信息泄露漏洞，该漏洞源于启用指定选项的审核设备时，可能会暴露敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.yisu.com/cve/53962.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-53538
- https://discuss.hashicorp.com/t/potentially-sensitive-data-is-printed-to-the-vault-logs/33775
- https://www.nsfocus.net/vulndb/97012
- https://cve.circl.lu/cve/CVE-2020-13223
- https://cve.imfht.com/detail/CVE-2020-13223
- https://cve.imfht.com/detail/CVE-2021-32074
- https://www.sentinelone.com/vulnerability-database/cve-2025-4166/
- https://discuss.hashicorp.com/t/hcsec-2025-09-vault-may-expose-sensitive-information-in-error-logs-when-processing-malformed-data-with-the-kv-v2-plugin/74717
- https://www.hashicorp.com/en/products/vault
- https://es.tradingview.com/news/panews:cafa07935acdf:0/
