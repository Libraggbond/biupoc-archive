---
title: 平升电子水库安全监管平台 SIMMaintainService.asmx存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 平升电子水库安全监管平台
published: '2023-11-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/rfqOQnQzqf8n7_Ig3rt4C7I6QJwdfpT1TI_iyxAw9vOotUq0nVGw6xaGgKMpr8n_RNCpYvKCNezDvlJ_Tf1V-iB74858jyXBMqVE1NY8TYBYicwXTbi0w2vixWirnRSG2-aVIVSvdkaYhyfH
references:
- https://www.ddpoc.com/DVB-2023-5585.html
---

# 平升电子水库安全监管平台 SIMMaintainService.asmx存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rfqOQnQzqf8n7_Ig3rt4C7I6QJwdfpT1TI_iyxAw9vOotUq0nVGw6xaGgKMpr8n_RNCpYvKCNezDvlJ_Tf1V-iB74858jyXBMqVE1NY8TYBYicwXTbi0w2vixWirnRSG2-aVIVSvdkaYhyfH) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：平升电子水库安全监管平台
- **收录日期**：2023-11-28
- **PoC 状态**：Not yet public

## 描述

唐山平升电子技术开发有限公司成立于1999年，专注于物联网智能设备研发制造和应用软件开发。开发的产品广泛服务于水务、环保、农业、安防、交通、气象、能源等领域。该公司的水库安全监管平台/WebServices/SIMMaintainService.asmx/GetAllRechargeRecordsBySIMCardId处simcardId参数存在SQL注入漏洞，攻击者可通过该漏洞获取数据库权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-5585.html
