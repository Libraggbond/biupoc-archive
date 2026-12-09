---
title: jeewms graphReportController SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: jeewms
product: JeeWMS
published: '2022-12-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dqbGsKjoKvFnbvdwdo4pkkDodPZ-oIgbGWFtD6FQb0SdrRKCRI0SvsseQ5GpbXaX9lxOdg3H91OVx-63fO6Uvz4xhxnE
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JEEWMS/JEEWMS%E7%B3%BB%E7%BB%9FgraphReportController.do%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://avd.aliyun.com/detail?id=AVD-2025-0392
- https://ddpoc.com/DVB-2025-8818.html
- https://cve.imfht.com/detail/CVE-2025-0392?lang=en
- https://nvd.nist.gov/vuln/detail/CVE-2025-0392
- https://gitee.com/erzhongxmu/JEEWMS/issues/IBFK93
- https://cn-sec.com/archives/4619173.html
- https://vuldb.com/vuln/291126
- https://github.com/advisories/GHSA-gc9p-x2hj-5595
---

# jeewms graphReportController SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dqbGsKjoKvFnbvdwdo4pkkDodPZ-oIgbGWFtD6FQb0SdrRKCRI0SvsseQ5GpbXaX9lxOdg3H91OVx-63fO6Uvz4xhxnE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：JeeWMS
- **收录日期**：2022-12-14
- **PoC 状态**：Not yet public

## 描述

jeewms是由灵鹿谷科技主导的开源项目，基于JAVA的仓库管理系统（支持自营和第三方），包含PDA端和WEB端。 jeewms存在SQL注入漏洞，攻击者可利用该漏洞获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JEEWMS/JEEWMS%E7%B3%BB%E7%BB%9FgraphReportController.do%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://avd.aliyun.com/detail?id=AVD-2025-0392
- https://ddpoc.com/DVB-2025-8818.html
- https://cve.imfht.com/detail/CVE-2025-0392?lang=en
- https://nvd.nist.gov/vuln/detail/CVE-2025-0392
- https://gitee.com/erzhongxmu/JEEWMS/issues/IBFK93
- https://cn-sec.com/archives/4619173.html
- https://vuldb.com/vuln/291126
- https://github.com/advisories/GHSA-gc9p-x2hj-5595
