---
title: 泛微OA办公系统 PluginViewServlet 认证绕过漏洞
cve: ''
severity: 严重
type: 权限绕过
vendor: 泛微
product: 泛微OA办公系统PluginViewServlet
published: '2023-06-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WjycwtuDfs-uj4LWyI-GYTJBF620tTGsoMVof_h77mPCYcD5hmVoNTSpOZcjsrIUpwqrH1w-KnQpZZpW2n-Dj2uD1ZVegt3OK6UnlxNf01naA92c
references:
- https://gobysec.net/updates#Weaver
---

# 泛微OA办公系统 PluginViewServlet 认证绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WjycwtuDfs-uj4LWyI-GYTJBF620tTGsoMVof_h77mPCYcD5hmVoNTSpOZcjsrIUpwqrH1w-KnQpZZpW2n-Dj2uD1ZVegt3OK6UnlxNf01naA92c) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：权限绕过
- **影响产品**：泛微OA办公系统PluginViewServlet
- **收录日期**：2023-06-15
- **PoC 状态**：Not yet public

## 描述

泛微OA 是一款专业强大的多功能办公管理软件，支持移动审批、考勤、查阅、共享等功能，有效的提高了用户的办公效率。泛微OA weaver.mobile.plugin.ecology.service.PluginViewServlet存在认证绕过漏洞，攻击者可实现任意登录获取管理员权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Weaver
