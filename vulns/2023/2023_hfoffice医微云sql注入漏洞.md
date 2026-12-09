---
title: HFOffice医微云SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: HFOffice
published: '2023-11-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9oK-oSPIRB25b0E3d7lS1X46oCFzYNwe-UnNMjhJ7YfiheIjsABGePAZy8vk1YRX3fWRi2DLteDbqxU
references:
- https://www.ddpoc.com/DVB-2023-5414.html
---

# HFOffice医微云SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9oK-oSPIRB25b0E3d7lS1X46oCFzYNwe-UnNMjhJ7YfiheIjsABGePAZy8vk1YRX3fWRi2DLteDbqxU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：HFOffice
- **收录日期**：2023-11-07
- **PoC 状态**：Not yet public

## 描述

红帆HFOffice医微云是广州红帆科技有限公司研发的专注医疗行政办公管理，与企业微信全方位结合，提供协同办公、知识库、专家系统、BI等应用，进一步帮助医院移动办公落地，成就面向医院管理的“智慧管理”。平台list接口处存在SQL注入漏洞，未经身份认证的攻击者可通过该漏洞获取数据库敏感信息及凭证，最终可能导致服务器失陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-5414.html
