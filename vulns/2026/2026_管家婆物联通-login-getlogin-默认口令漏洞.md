---
title: 管家婆物联通 /Login/getLogin 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: ''
product: 管家婆物联通
published: '2026-06-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/QcrpC63Pxy2BNRcpYPIMDxCRcdqy6g9ojwbzuH2QdOTq5sS4Hlo0pXwR4cMR_86pN5pfGEB__B5pyDrmTuy7Xg4_stuev1WF_aBvtJE
references:
- https://gobysec.net/updates#
---

# 管家婆物联通 /Login/getLogin 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QcrpC63Pxy2BNRcpYPIMDxCRcdqy6g9ojwbzuH2QdOTq5sS4Hlo0pXwR4cMR_86pN5pfGEB__B5pyDrmTuy7Xg4_stuev1WF_aBvtJE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：管家婆物联通
- **收录日期**：2026-06-18
- **PoC 状态**：Not yet public

## 描述

管家婆物联通是一款为管家婆ERP系统提供移动端扩展功能的应用程序，支持巡店管理、配送管理、日常办公、数据查询等功能模块，广泛应用于各类使用管家婆ERP的企业。管家婆物联通 /Login/getLogin 接口存在默认口令漏洞，默认用户名“超级用户”密码为空，攻击者可直接登录系统后台，查看客户信息、商品档案、业务数据等敏感资料。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#
