---
title: SourceCodester Online Eyewear Shop 注入漏洞
cve: ''
severity: 中危
type: 其他
vendor: ''
product: SourceCodester
published: '2025-04-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Zs2PW-z1MEuHJHPN6LeuWEBcziinh-DOvgD_PRjNH607OxQA_Nb282WkGK3WNK5ByNWolk_QU7AG9wlxEm-XCKgFG4s3aygD
references:
- https://cve.imfht.com/detail/CVE-2025-3817
- https://avd.aliyun.com/detail?id=AVD-2024-9081
- https://www.knowsafe.com/ti/info/0/992331
- https://github.com/gh-ost00/CVE-2024-8949-POC
- https://vuldb.com/?submit.423231
- https://radar.offseq.com/threat/cve-2025-4173-sql-injection-in-sourcecodester-online-eyewear-shop-bebdae
- https://nvd.nist.gov/vuln/detail/cve-2025-4173
- https://www.cve.org/CVERecord?id=CVE-2025-3817
- https://app.opencve.io/cve/?product=online_eyewear_shop&vendor=sourcecodester
- https://vuldb.com/?id.305723
- https://nvd.nist.gov/vuln/detail/CVE-2023-1969
- https://www.exploit-db.com/exploits/51246
- https://github.com/huashuocc/cve/blob/main/sql.md
---

# SourceCodester Online Eyewear Shop 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Zs2PW-z1MEuHJHPN6LeuWEBcziinh-DOvgD_PRjNH607OxQA_Nb282WkGK3WNK5ByNWolk_QU7AG9wlxEm-XCKgFG4s3aygD) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：SourceCodester
- **收录日期**：2025-04-22
- **PoC 状态**：Not yet public

## 描述

SourceCodester Online Eyewear Shop是SourceCodester开源的一个使用 PHP 和 MySQL 开发的在线眼镜店网站项目，它提供了一个在线购物和订购平台，面向眼镜业务及其潜在客户。 SourceCodester Online Eyewear Shop 1.0版本存在注入漏洞，该漏洞源于对文件/oews/classes/Master.php中参数ID的错误操作导致SQL注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2025-3817
- https://avd.aliyun.com/detail?id=AVD-2024-9081
- https://www.knowsafe.com/ti/info/0/992331
- https://github.com/gh-ost00/CVE-2024-8949-POC
- https://vuldb.com/?submit.423231
- https://radar.offseq.com/threat/cve-2025-4173-sql-injection-in-sourcecodester-online-eyewear-shop-bebdae
- https://nvd.nist.gov/vuln/detail/cve-2025-4173
- https://www.cve.org/CVERecord?id=CVE-2025-3817
- https://app.opencve.io/cve/?product=online_eyewear_shop&vendor=sourcecodester
- https://vuldb.com/?id.305723
- https://nvd.nist.gov/vuln/detail/CVE-2023-1969
- https://www.exploit-db.com/exploits/51246
- https://github.com/huashuocc/cve/blob/main/sql.md
