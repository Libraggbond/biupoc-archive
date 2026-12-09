---
title: 网络与信息安全风险监控预警系统druid未授权访问
cve: ''
severity: 中危
type: 信息泄漏
vendor: apache
product: 网络与信息安全风险监控预警系统druid
published: '2021-02-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4b2YjoIMwg1BQujH-Ah2FUNQBWQ1hMHbH4PMTrMsxwEfe9paesXDkywN7LIpuh_CkzZ0XcxRymFI6elM2aWoURtCHeP7NPEQASE5M0lZE73mlwQcZG_3FAkOE0c
references:
- https://www.ddpoc.com/DVB-2021-2301.html
---

# 网络与信息安全风险监控预警系统druid未授权访问

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4b2YjoIMwg1BQujH-Ah2FUNQBWQ1hMHbH4PMTrMsxwEfe9paesXDkywN7LIpuh_CkzZ0XcxRymFI6elM2aWoURtCHeP7NPEQASE5M0lZE73mlwQcZG_3FAkOE0c) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄漏
- **影响产品**：网络与信息安全风险监控预警系统druid
- **收录日期**：2021-02-02
- **PoC 状态**：Not yet public

## 描述

网络与信息安全风险监控预警系统存在SpringBootdruid数据库监控/druid/index.html文件未授权访问漏洞，导致可对数据库进行实时监控、盗取数据等恶意操作，如果监控了SESSION和URI还可发生更多安全问题，如通过泄露的URI可能获取到后台路径，根据泄露的SESSION就可能登录WEB后台，造成更大损失。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2301.html
