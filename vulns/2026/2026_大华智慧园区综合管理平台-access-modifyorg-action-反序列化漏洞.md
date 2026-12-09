---
title: 大华智慧园区综合管理平台 access modifyOrg.action 反序列化漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 大华
product: 大华智慧园区综合管理平台
published: '2026-01-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DmYYmgT72_3xbg-GtJ_dkcfbZDqluiH05afpsCSrOFq0_HOS39FONBMMuLMuB9y9zPFLSRLynZgu-z_nK3y351Ge1Lm65Eo4jgsz6O0XcC-V7mDlRyvSsmocw02eX44zNefmeSWyLXkkeg
references:
- https://ddpoc.com/DVB-2026-10615.html
- https://cn-sec.com/archives/4797577.html
- https://cn-sec.com/archives/tag/%E5%A4%A7%E5%8D%8E%E6%99%BA%E6%85%A7%E5%9B%AD%E5%8C%BA%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0
- https://cn-sec.com/archives/tag/accessmodifyorg-action
- https://vip.bdziyi.com/category/ldxq/page/4/
- https://ddpoc.com/DVB-2021-2915.html
- https://github.com/bmth666/bmth_notes/blob/main/%E5%A4%A7%E5%8D%8E%E6%99%BA%E6%85%A7%E5%9B%AD%E5%8C%BA%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%20%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90(%E5%85%88%E7%9F%A5%E9%A6%96%E5%8F%91).md
---

# 大华智慧园区综合管理平台 access modifyOrg.action 反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DmYYmgT72_3xbg-GtJ_dkcfbZDqluiH05afpsCSrOFq0_HOS39FONBMMuLMuB9y9zPFLSRLynZgu-z_nK3y351Ge1Lm65Eo4jgsz6O0XcC-V7mDlRyvSsmocw02eX44zNefmeSWyLXkkeg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：大华智慧园区综合管理平台
- **收录日期**：2026-01-07
- **PoC 状态**：Not yet public

## 描述

大华智慧园区综合管理平台 access modifyOrg.action 反序列化漏洞，未经过身份认证的远程攻击者可利用此漏洞执行任意代码，进而控制整个系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2026-10615.html
- https://cn-sec.com/archives/4797577.html
- https://cn-sec.com/archives/tag/%E5%A4%A7%E5%8D%8E%E6%99%BA%E6%85%A7%E5%9B%AD%E5%8C%BA%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0
- https://cn-sec.com/archives/tag/accessmodifyorg-action
- https://vip.bdziyi.com/category/ldxq/page/4/
- https://ddpoc.com/DVB-2021-2915.html
- https://github.com/bmth666/bmth_notes/blob/main/%E5%A4%A7%E5%8D%8E%E6%99%BA%E6%85%A7%E5%9B%AD%E5%8C%BA%E7%BB%BC%E5%90%88%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%20%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90(%E5%85%88%E7%9F%A5%E9%A6%96%E5%8F%91).md
