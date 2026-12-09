---
title: 朗新天霁eHR GetFunc_code.asmx 存在SQL注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: ''
product: 朗新天霁eHR
published: '2024-07-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bNOgxBx6DPCuQhmfAyl7gIUvWLcwUBVNhCrxTsx_R2ykJZWjHv7_VdCm6w-hwqTAUqZGKr2Q4N4s_AQdJHL4FM_T3AZGxDtvMoU5Yu3M-PQzGQ
references:
- https://www.ddpoc.com/DVB-2024-7406.html
---

# 朗新天霁eHR GetFunc_code.asmx 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bNOgxBx6DPCuQhmfAyl7gIUvWLcwUBVNhCrxTsx_R2ykJZWjHv7_VdCm6w-hwqTAUqZGKr2Q4N4s_AQdJHL4FM_T3AZGxDtvMoU5Yu3M-PQzGQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：朗新天霁eHR
- **收录日期**：2024-07-04
- **PoC 状态**：Not yet public

## 描述

朗新天霁eHRGetFunc_code.asmx接口的GetMessage、GetShortMessage、GetToken等多个实例处存在SQL注入漏洞,未经身份验证的远程攻击者通过利用SQL注入漏洞配合数据库xp_cmdshell可以执行任意命令，从而控制服务器。经过分析与研判，该漏洞利用难度低，建议尽快修复

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-7406.html
