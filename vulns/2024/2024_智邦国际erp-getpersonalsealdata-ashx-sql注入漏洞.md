---
title: 智邦国际ERP GetPersonalSealData.ashx SQL注入漏洞
cve: ''
severity: 中危
type: Injection
vendor: ''
product: 智邦国际ERP
published: '2024-07-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6bI-CLkLe3LUDNmKB7fRpHWWydUv6yYC5ftNUCknREEjEMhtyFmxrYcW0Bpxm-aZszNRfJuT3JVGerjw1n8wPUSaQ0yDN-gztYEPqPJ_vIfiS-4
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E6%99%BA%E9%82%A6%E5%9B%BD%E9%99%85ERP/%E6%99%BA%E9%82%A6%E5%9B%BD%E9%99%85ERP-GetPersonalSealData.ashx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2432933.html
- https://www.6cloudtech.com/portal/article/index/id/1325.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.gitlink.org.cn/dnrops/2024-HW-PocLib
---

# 智邦国际ERP GetPersonalSealData.ashx SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6bI-CLkLe3LUDNmKB7fRpHWWydUv6yYC5ftNUCknREEjEMhtyFmxrYcW0Bpxm-aZszNRfJuT3JVGerjw1n8wPUSaQ0yDN-gztYEPqPJ_vIfiS-4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Injection
- **影响产品**：智邦国际ERP
- **收录日期**：2024-07-27
- **PoC 状态**：Not yet public

## 描述

智邦国际ERP存在SQL注入漏洞。此漏洞是由于GetPersonalSealData.ashx对userId参数缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E6%99%BA%E9%82%A6%E5%9B%BD%E9%99%85ERP/%E6%99%BA%E9%82%A6%E5%9B%BD%E9%99%85ERP-GetPersonalSealData.ashx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2432933.html
- https://www.6cloudtech.com/portal/article/index/id/1325.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.gitlink.org.cn/dnrops/2024-HW-PocLib
