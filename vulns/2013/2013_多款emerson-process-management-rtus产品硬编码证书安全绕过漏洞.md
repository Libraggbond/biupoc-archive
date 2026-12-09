---
title: 多款Emerson Process Management RTUs产品硬编码证书安全绕过漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: Emerson Process Management RTUs
published: '2013-10-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Us5ntxejL_G5nktKMFzFG5nM45Rap5-jbOGUs90t68P3ISsVu5aonStd9E6fhwS22nZUpH2UALM36OY4IA6lbHo6SS0ZFV-5HcHEq_JO8DdITBSdRlabM0qC9BVU01AjBvlSo6NNcQ
references:
- https://www.icsisia.com/industry/content-697.html
- https://cve.imfht.com/detail/CVE-2013-0694?lang=en
- https://www.cisa.gov/news-events/ics-advisories/icsa-13-259-01a
- https://cve.imfht.com/detail/CVE-2013-0694
---

# 多款Emerson Process Management RTUs产品硬编码证书安全绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Us5ntxejL_G5nktKMFzFG5nM45Rap5-jbOGUs90t68P3ISsVu5aonStd9E6fhwS22nZUpH2UALM36OY4IA6lbHo6SS0ZFV-5HcHEq_JO8DdITBSdRlabM0qC9BVU01AjBvlSo6NNcQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Emerson Process Management RTUs
- **收录日期**：2013-10-03
- **PoC 状态**：Not yet public

## 描述

Emerson Process Management ROC800 RTUs是美国艾默生电气（Emerson Electric）公司的远程终端单元（RTU）产品，具有在控制设备上执行多个PLC（工业环境下数字运算操作电子装置）的功能。ROC800、ROC800L、DL8000这三种产品使用了ROC800 RTUs。 Emerson Process Management中使用了ROC800 RTUs的多款产品中存在安全漏洞。远程攻击者可通过在ROC800 ROM中的已知证书，利用该漏洞获取底层操作系统的shell访问权限。以下产品及版本受到影响：ROC800 3.50及之前的版本，DL8000 2.30及之前的版本，ROC800L 1.20及之前的版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.icsisia.com/industry/content-697.html
- https://cve.imfht.com/detail/CVE-2013-0694?lang=en
- https://www.cisa.gov/news-events/ics-advisories/icsa-13-259-01a
- https://cve.imfht.com/detail/CVE-2013-0694
