---
title: CicadasCMS 命令注入漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: ''
product: CicadasCMS
published: '2025-04-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gjYWHERN7cwZBzQ3Mq2JghDx_Vt0xK0c31cxTMUWPPFhLzKPQHUgCFow29EBeLDgxfuwV--V_ns
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-3816
- https://vuldb.com/?submit.555555
- https://www.sentinelone.com/vulnerability-database/cve-2025-1556/
- https://avd.aliyun.com/detail?id=AVD-2025-2625
- https://avd.aliyun.com/detail?id=AVD-2025-2624
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-06474
- https://github.com/FightingLzn9/vul/blob/main/CicadasCMS(2).md
- https://cve.imfht.com/product/CicadasCMS?lang=en
- https://nvd.nist.gov/vuln/detail/CVE-2025-2624
- https://github.com/advisories/GHSA-84h6-29cg-37g9
---

# CicadasCMS 命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gjYWHERN7cwZBzQ3Mq2JghDx_Vt0xK0c31cxTMUWPPFhLzKPQHUgCFow29EBeLDgxfuwV--V_ns) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：CicadasCMS
- **收录日期**：2025-04-22
- **PoC 状态**：Not yet public

## 描述

CicadasCMS是中国westboy个人开发者的一款基于 SpringBoot Mybatis SpringSecurity Vue 开发的内容管理框架。 CicadasCMS 2.0版本存在命令注入漏洞，该漏洞源于文件/system/schedule/save中计划任务组件存在os命令注入问题。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-3816
- https://vuldb.com/?submit.555555
- https://www.sentinelone.com/vulnerability-database/cve-2025-1556/
- https://avd.aliyun.com/detail?id=AVD-2025-2625
- https://avd.aliyun.com/detail?id=AVD-2025-2624
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-06474
- https://github.com/FightingLzn9/vul/blob/main/CicadasCMS(2).md
- https://cve.imfht.com/product/CicadasCMS?lang=en
- https://nvd.nist.gov/vuln/detail/CVE-2025-2624
- https://github.com/advisories/GHSA-84h6-29cg-37g9
