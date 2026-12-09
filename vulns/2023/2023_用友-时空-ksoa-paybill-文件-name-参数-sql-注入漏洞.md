---
title: 用友-时空 KSOA PayBill 文件 name 参数 SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 用友
product: 用友时空KSOA PayBill
published: '2023-08-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ePcBrEdlVnPk__RG13NJHZ29UC8AhaGcF3qTkjZE3YsXzmVzGL-r-kzHKuyNcjMvieCQrqS3l7N_oZjWV58DlzOfViEy62eOjHJe5MGiMIujKN1fxUnel-c
references:
- https://gobysec.net/updates#Yongyou-KSOA
---

# 用友-时空 KSOA PayBill 文件 name 参数 SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ePcBrEdlVnPk__RG13NJHZ29UC8AhaGcF3qTkjZE3YsXzmVzGL-r-kzHKuyNcjMvieCQrqS3l7N_oZjWV58DlzOfViEy62eOjHJe5MGiMIujKN1fxUnel-c) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：用友时空KSOA PayBill
- **收录日期**：2023-08-10
- **PoC 状态**：Not yet public

## 描述

用友-时空 KSOA 是建立在 SOA 理念指导下研发的新一代产品，是根据流通企业前沿的 IT 需求推出的统一的IT基础架构，它可以让流通企业各个时期建立的 IT 系统之间彼此轻松对话。用友-时空 KSOA PayBill 存在 sql 注入漏洞，攻击者可通过 xp_cmdshell 执行任意命令获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Yongyou-KSOA
