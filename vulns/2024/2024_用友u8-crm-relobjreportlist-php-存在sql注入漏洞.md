---
title: 用友U8 CRM relobjreportlist.php 存在SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: 用友
product: 用友U8+
published: '2024-09-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6YpSVtBSEAVVMrkU7_1D7EUJx2tCw7ePzQvyw4uDJdSV0vk53889vvhf1y_PL95FF5fMdInF9KDYzBDEwjqCGiE3SbPPpyfePdlQAG9Eqoan1w
references: []
---

# 用友U8 CRM relobjreportlist.php 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6YpSVtBSEAVVMrkU7_1D7EUJx2tCw7ePzQvyw4uDJdSV0vk53889vvhf1y_PL95FF5fMdInF9KDYzBDEwjqCGiE3SbPPpyfePdlQAG9Eqoan1w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：用友U8+
- **收录日期**：2024-09-13
- **PoC 状态**：Not yet public

## 描述

用友 U8 CRM客户关系管理系统 relobjreportlist.php文件存在SQL注入漏洞，未经身份验证的攻击者通过漏洞执行任意SQL语句，调用xp_cmdshell写入后门文件，执行任意代码，从而获取到服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
