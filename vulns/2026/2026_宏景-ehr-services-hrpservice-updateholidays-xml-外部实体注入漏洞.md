---
title: 宏景 ehr /services/HrpService updateHolidays XML 外部实体注入漏洞
cve: ''
severity: 高危
type: XML外部实体注入
vendor: 宏景
product: 宏景ehr
published: '2026-04-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/v0l_h6fu2MzwPt1p-0FrVhOtj_6E2D0FoqpWf6PCSbI_hSUWXe0a3pla0nHwuzUqguPEEcjhFi_aY8o9wRCaW-fAPMB6fVa6FSOtIW3M2i8TTCV3ZwloQg0_0Gl1fd5h04I
references:
- https://mrxn.net/jswz/hjsoft-services-HrpServices-XXE.html
- https://cn-sec.com/archives/4144575.html
- https://idocdown.com/app/articles/blogs/detail/16105
- https://www.ddpoc.com/DVB-2023-5108.html
- https://cn-sec.com/archives/1001030.html
---

# 宏景 ehr /services/HrpService updateHolidays XML 外部实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/v0l_h6fu2MzwPt1p-0FrVhOtj_6E2D0FoqpWf6PCSbI_hSUWXe0a3pla0nHwuzUqguPEEcjhFi_aY8o9wRCaW-fAPMB6fVa6FSOtIW3M2i8TTCV3ZwloQg0_0Gl1fd5h04I) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XML外部实体注入
- **影响产品**：宏景ehr
- **收录日期**：2026-04-03
- **PoC 状态**：Not yet public

## 描述

宏景 ehr 是一款人力资源管理系统，提供全面的人力资源管理解决方案。宏景 ehr 的 /services/HrpServices 接口 updateHolidays 方法存在 XML 外部实体注入（XXE）漏洞，攻击者可以通过该漏洞读取服务器上的敏感文件或执行其他恶意操作，从而对系统的安全性造成威胁。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/hjsoft-services-HrpServices-XXE.html
- https://cn-sec.com/archives/4144575.html
- https://idocdown.com/app/articles/blogs/detail/16105
- https://www.ddpoc.com/DVB-2023-5108.html
- https://cn-sec.com/archives/1001030.html
