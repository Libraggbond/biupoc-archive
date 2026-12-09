---
title: PEPM Cookie 代码执行漏洞
cve: ''
severity: 严重
type: HW-2024,代码执行
vendor: ''
product: PEPM Cookie
published: '2024-08-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3JhzCWdC7arCGoO65zcmy3PGf2wuIXqQsnw-CXdQKAdE3U8wnMS3OKWSTZOLbAwpgway6giSnA
references: []
---

# PEPM Cookie 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3JhzCWdC7arCGoO65zcmy3PGf2wuIXqQsnw-CXdQKAdE3U8wnMS3OKWSTZOLbAwpgway6giSnA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：HW-2024,代码执行
- **影响产品**：PEPM Cookie
- **收录日期**：2024-08-06
- **PoC 状态**：Not yet public

## 描述

PEPM是由苏州梓川信息科技有限公司开发的中国领先股权投资管理软件。PEPM致力于将成熟互联网技术与企业业务应用结合，为用户提供专业、易用且低成本的软件服务。PEPM覆盖了募、投、管、退等基金运营和业绩管理的各个环节，满足投资机构从项目筛选、尽职调查、投资决策、投后管理到退出清算的全流程管理需求。PEPM系统存在远程代码执行漏洞，Cookie的auth字段存在反序列化漏洞，攻击者可构造反序列化链生成恶意数据，执行任意PHP代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
