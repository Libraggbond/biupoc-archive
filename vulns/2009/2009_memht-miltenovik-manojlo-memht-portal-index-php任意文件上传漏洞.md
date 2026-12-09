---
title: Memht Miltenovik Manojlo MemHT Portal index.php任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: MemHT Portal
published: '2009-01-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yc_nbE_7YTipG7-kcfj7-oAZxhrsHzlNW-aGwQOb84K1L41Lv0cmcmM6Usw2pMkAsKyj11aM2dU6blykfFZJIBGO1_SQ5OZc-uZfAZgx-tcqut8W-vE_swh_5W_arQZFpbQ
references:
- https://www.cve.org/CVERecord?id=CVE-2009-0372
- https://nvd.nist.gov/vuln/detail/CVE-2009-0372
- https://cxsecurity.com/cveproduct/8506/13848/memht_portal/
- https://strobes.co/vi/cve/CVE-2009-0372/
---

# Memht Miltenovik Manojlo MemHT Portal index.php任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yc_nbE_7YTipG7-kcfj7-oAZxhrsHzlNW-aGwQOb84K1L41Lv0cmcmM6Usw2pMkAsKyj11aM2dU6blykfFZJIBGO1_SQ5OZc-uZfAZgx-tcqut8W-vE_swh_5W_arQZFpbQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：MemHT Portal
- **收录日期**：2009-01-31
- **PoC 状态**：Not yet public

## 描述

Miltenovik Manojlo MemHT Portal 4.0.1及之前版本中的index.php存在未限制文件上传漏洞。远程认证用户可以借助一个用户编辑剖面图行动，先上传一个带有可执行性扩展名和图像内容的文件，然后再借助一个对images/avatar/uploaded/中的文件的直接请求来访问它，从而实现任意代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cve.org/CVERecord?id=CVE-2009-0372
- https://nvd.nist.gov/vuln/detail/CVE-2009-0372
- https://cxsecurity.com/cveproduct/8506/13848/memht_portal/
- https://strobes.co/vi/cve/CVE-2009-0372/
