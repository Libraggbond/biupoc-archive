---
title: Bitbucket Server V4.8 /admin / 未授权访问漏洞
cve: ''
severity: 中危
type: 未授权访问,两高一弱
vendor: atlassian
product: Bitbucket Server
published: '2024-09-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/06msVBUknWKFtdrkMAfO-kMQKYLNr1JRhzZxcvMDgXEk7iZRcGO9uITLQZ9QNV3X0lGA9if4RnOUavWHFdsPMz5psyWYXQ_kNppdL4bqSw
references: []
---

# Bitbucket Server V4.8 /admin / 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/06msVBUknWKFtdrkMAfO-kMQKYLNr1JRhzZxcvMDgXEk7iZRcGO9uITLQZ9QNV3X0lGA9if4RnOUavWHFdsPMz5psyWYXQ_kNppdL4bqSw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问,两高一弱
- **影响产品**：Bitbucket Server
- **收录日期**：2024-09-20
- **PoC 状态**：Not yet public

## 描述

Bitbucket Cloud 是一款基于 Git 的代码托管与协作工具，专为团队打造。Bitbucket 一流的 Jira 和 Trello 集成旨在集结整个软件团队以便共同处理一个项目。Bitbucket Server 版本小于V4.8 存在未授权访问漏洞，其中出现了一个通过 %20 绕过权限的漏洞，导致任何用户可获取敏感数据

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
