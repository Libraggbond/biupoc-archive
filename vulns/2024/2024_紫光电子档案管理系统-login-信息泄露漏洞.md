---
title: 紫光电子档案管理系统 login 信息泄露漏洞
cve: ''
severity: 高危
type: 信息泄露,HW-2024
vendor: 紫光
product: 紫光电子档案管理系统
published: '2024-08-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/UBgH5JiLmVOy8QXaSgnFWAhdTRYHH-SB5TSoexPjxUC0MEWazFVFtau3kHZ18gZ_Pny3vVqp4Yx24T417rJQqPJU8eabK4Z5jDDq7ry3Y0xSsg
references: []
---

# 紫光电子档案管理系统 login 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UBgH5JiLmVOy8QXaSgnFWAhdTRYHH-SB5TSoexPjxUC0MEWazFVFtau3kHZ18gZ_Pny3vVqp4Yx24T417rJQqPJU8eabK4Z5jDDq7ry3Y0xSsg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄露,HW-2024
- **影响产品**：紫光电子档案管理系统
- **收录日期**：2024-08-20
- **PoC 状态**：Not yet public

## 描述

紫光电子档案管理系统是由紫光软件系统有限公司自主研发的通用档案管理系统，是一套具有先进性、安全性、前瞻性的综合档案管理平台。该系统存在任意文件上传漏洞，恶意用户可通过此漏洞进行上传一些具有威胁的文件，包含恶意脚本、程序等。其 login&nbsp;接口存在信息泄露漏洞，未经授权的攻击者访问，可能会获得敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
