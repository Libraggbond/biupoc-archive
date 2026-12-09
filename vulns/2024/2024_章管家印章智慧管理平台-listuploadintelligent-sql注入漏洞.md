---
title: 章管家印章智慧管理平台 listUploadIntelligent SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 章管家印章智慧管理平台
published: '2024-08-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NLRVORGiBu1f7I57NqiS9_rK5WvXxvUWQihas0xj2WbN2S2fkRZ-ZA2BXsSR40pSB9b7oz6BtY4bnozEQaCntM7qpEZV0DxG1yYFEVPAI2F8XkfMV_dBrIkWhQH9dZIGg1Y
references: []
---

# 章管家印章智慧管理平台 listUploadIntelligent SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NLRVORGiBu1f7I57NqiS9_rK5WvXxvUWQihas0xj2WbN2S2fkRZ-ZA2BXsSR40pSB9b7oz6BtY4bnozEQaCntM7qpEZV0DxG1yYFEVPAI2F8XkfMV_dBrIkWhQH9dZIGg1Y) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：章管家印章智慧管理平台
- **收录日期**：2024-08-13
- **PoC 状态**：Not yet public

## 描述

章管家印章智慧管理平台存在SQL注入漏洞。该漏洞出现在 /app/message/listUploadIntelligent.htm 路径中，攻击者可以通过注入恶意SQL代码来操纵数据库。在成功利用此漏洞后，攻击者不仅可以读取、修改或删除数据库中的敏感数据，还可能进一步获取数据库服务器的系统权限，执行系统命令，从而对整个系统造成更广泛的破坏和控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
