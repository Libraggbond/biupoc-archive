---
title: TreasureHunt 注入漏洞
cve: ''
severity: 中危
type: 其他
vendor: ''
product: TreasureHunt
published: '2024-12-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/asZLbxpKAXJ2CspVm7iaAoRihPkmK1Gezg9Xih-ftmir-p6gA1dyZ-a_wXA1IJeIU4A
references:
- https://avd.aliyun.com/detail?id=AVD-2024-12895
- https://vuldb.com/zh/?id.289165
- https://nvd.nist.gov/vuln/detail/CVE-2024-12894
- https://cve.imfht.com/detail/CVE-2024-12894
- https://cve.imfht.com/detail/CVE-2024-12895
- https://vuldb.com/vuln/289164
- https://cert.kenet.or.ke/cve-2024-12895-treasurehuntgame-treasurehunt-sql-injection
- https://cert.kenet.or.ke/cve-2024-12894-treasurehuntgame-treasurehunt-sql-injection-vuln
- https://www.tenable.com/cve/CVE-2024-12895
- https://access.redhat.com/security/cve/cve-2024-12894
---

# TreasureHunt 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/asZLbxpKAXJ2CspVm7iaAoRihPkmK1Gezg9Xih-ftmir-p6gA1dyZ-a_wXA1IJeIU4A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：TreasureHunt
- **收录日期**：2024-12-24
- **PoC 状态**：Not yet public

## 描述

TreasureHunt是TreasureHuntGame开源的一个用于教授计算机安全的自动问题生成工具和挑战型竞赛。 TreasureHunt 963e0e0版本及之前版本存在注入漏洞，该漏洞源于对参数 usuario 的错误操作会导致 sql 注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2024-12895
- https://vuldb.com/zh/?id.289165
- https://nvd.nist.gov/vuln/detail/CVE-2024-12894
- https://cve.imfht.com/detail/CVE-2024-12894
- https://cve.imfht.com/detail/CVE-2024-12895
- https://vuldb.com/vuln/289164
- https://cert.kenet.or.ke/cve-2024-12895-treasurehuntgame-treasurehunt-sql-injection
- https://cert.kenet.or.ke/cve-2024-12894-treasurehuntgame-treasurehunt-sql-injection-vuln
- https://www.tenable.com/cve/CVE-2024-12895
- https://access.redhat.com/security/cve/cve-2024-12894
