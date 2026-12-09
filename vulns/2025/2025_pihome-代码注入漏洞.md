---
title: PiHome 代码注入漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: ''
product: PiHome
published: '2025-03-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/izaMBAJXUFFG8Bk6KWFwJ0T7rr0RNtim_1bji0sqPW-G6hD8jvFArFE8F8sKnCb78k6pNQ
references:
- https://cve.imfht.com/detail/CVE-2025-1185
- https://www.everydaysparkling.com/my-first-cve-sql-injection-in-pihome-v1-77-cve-2025-1184/
- https://cert.kenet.or.ke/cve-2025-1184-pihome-sql-injection-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-1184
- https://avd.aliyun.com/detail?id=AVD-2020-14971
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Pi-hole/%EF%BC%88CVE%202020-8816%EF%BC%89Pi-hole%20%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://github.com/janssensjelle/published-pocs/blob/main/pihomehvac_xss_home.md
---

# PiHome 代码注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/izaMBAJXUFFG8Bk6KWFwJ0T7rr0RNtim_1bji0sqPW-G6hD8jvFArFE8F8sKnCb78k6pNQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：PiHome
- **收录日期**：2025-03-02
- **PoC 状态**：Not yet public

## 描述

PiHome是PiHomeHVAC个人开发者的一个家庭自动化系统。 PiHome 2.0版本存在代码注入漏洞，该漏洞源于对参数 page_name 的错误操作会导致跨站点脚本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2025-1185
- https://www.everydaysparkling.com/my-first-cve-sql-injection-in-pihome-v1-77-cve-2025-1184/
- https://cert.kenet.or.ke/cve-2025-1184-pihome-sql-injection-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2025-1184
- https://avd.aliyun.com/detail?id=AVD-2020-14971
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Pi-hole/%EF%BC%88CVE%202020-8816%EF%BC%89Pi-hole%20%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://github.com/janssensjelle/published-pocs/blob/main/pihomehvac_xss_home.md
