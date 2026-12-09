---
title: Gitlab 未授权访问漏洞
cve: ''
severity: 低危
type: 未授权访问
vendor: gitlab
product: Gitlab
published: '2024-04-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VTBY5SkBzIxSlJStwNdPoUxEE1P8t9jhDTv79Kdg_UtqYo5mtZneUdBs-XWriven92pFHn6vDg
references:
- https://gobysec.net/updates#Gitlab
---

# Gitlab 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VTBY5SkBzIxSlJStwNdPoUxEE1P8t9jhDTv79Kdg_UtqYo5mtZneUdBs-XWriven92pFHn6vDg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：未授权访问
- **影响产品**：Gitlab
- **收录日期**：2024-04-03
- **PoC 状态**：Not yet public

## 描述

GitLab是一个利用 Ruby on Rails 开发的开源应用程序，实现一个自托管的Git项目仓库，可通过Web界面进行访问公开的或者私人项目。&nbsp;GitLab 存在未授权漏洞，攻击者可以利用此漏洞访问项目，通过查看和了解项目源代码对相应系统发起进一步的攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Gitlab
