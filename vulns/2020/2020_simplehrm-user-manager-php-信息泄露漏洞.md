---
title: SimpleHRM user_manager.php 信息泄露漏洞
cve: ''
severity: 高危
type: 敏感信息泄露
vendor: ''
product: SimpleHRM
published: '2020-01-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/eRY1hb6-m4t55DYtwgjJChwWpO91QYVi-XF0cOm0Hh9Jvq6ZxXN1SuMCwf-fse7pr8QHWARPonjzlOiXZAv_63cxl__62B7y
references: []
---

# SimpleHRM user_manager.php 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eRY1hb6-m4t55DYtwgjJChwWpO91QYVi-XF0cOm0Hh9Jvq6ZxXN1SuMCwf-fse7pr8QHWARPonjzlOiXZAv_63cxl__62B7y) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：敏感信息泄露
- **影响产品**：SimpleHRM
- **收录日期**：2020-01-28
- **PoC 状态**：Not yet public

## 描述

SimpleHRM是一套人力资源管理系统。该系统提供了一个简单易用的HR部门的管理界面，包括雇员管理、离职管理、收益、提醒等功能。 SimpleHRM 2.3之前的版本中的user_manager.php中存在信息泄露漏洞。该漏洞源于网络系统或产品在运行过程中存在配置等错误。未授权的攻击者可利用漏洞获取受影响组件敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
