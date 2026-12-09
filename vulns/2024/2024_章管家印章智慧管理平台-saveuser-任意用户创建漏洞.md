---
title: 章管家印章智慧管理平台 saveUser 任意用户创建漏洞
cve: ''
severity: 高危
type: 鉴权绕过
vendor: ''
product: 章管家印章智慧管理平台
published: '2024-08-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dGA9gSh2rGPAm4yvQ-Y-7y6vFpHXB1EdT7jGdYF98KSNBBsOFPDcsqBoDNPz9-Mj6eXVKH0uvOMj66CvUyMAo3UYlEj5s7koQFpWUUXsM_EWbi7gzY3PSWvLTRkcCw
references: []
---

# 章管家印章智慧管理平台 saveUser 任意用户创建漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dGA9gSh2rGPAm4yvQ-Y-7y6vFpHXB1EdT7jGdYF98KSNBBsOFPDcsqBoDNPz9-Mj6eXVKH0uvOMj66CvUyMAo3UYlEj5s7koQFpWUUXsM_EWbi7gzY3PSWvLTRkcCw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：鉴权绕过
- **影响产品**：章管家印章智慧管理平台
- **收录日期**：2024-08-05
- **PoC 状态**：Not yet public

## 描述

章管家印章智慧管理平台中的 saveUser 接口存在任意用户创建漏洞。攻击者通过发送特制的POST请求，利用该接口创建任意用户账户。由于系统对用户创建请求的验证不充分，攻击者能够使用自定义的用户信息在平台上创建有效账户，进而获取未授权访问和操作权限，威胁平台安全。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
