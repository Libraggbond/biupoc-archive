---
title: SimpleHRM SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: SimpleHRM
published: '2014-03-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kA3UiSV7lJcGF8ZCd58Q3hD6YPBKXmApFH7e0WIk7D1dqtDLEMZoP0sQ9zlKyD2wz2A
references: []
---

# SimpleHRM SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kA3UiSV7lJcGF8ZCd58Q3hD6YPBKXmApFH7e0WIk7D1dqtDLEMZoP0sQ9zlKyD2wz2A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：SimpleHRM
- **收录日期**：2014-03-01
- **PoC 状态**：Not yet public

## 描述

SimpleHRM是一套人力资源管理系统。该系统提供了一个简单易用的HR部门的管理界面，包括雇员管理、离职管理、收益、提醒等功能。 SimpleHRM 2.3和2.2版本中的flexycms/modules/user/user_manager.php脚本的登录页面存在SQL注入漏洞，该漏洞源于index.php/user/setLogin脚本没有充分过滤‘username’参数。远程攻击者可利用该漏洞执行任意SQL命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
