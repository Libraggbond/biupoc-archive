---
title: GitLab /users/sign_in 默认口令漏洞
cve: ''
severity: 中危
type: 默认口令,两高一弱
vendor: gitlab
product: GitLab
published: '2024-10-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TGZmXioHQx4idFj_8hpUPt8LNjczJdAgP3-koMdVgMY4xZEKTrrkhh79JThANzCvvor3A7zmPayFi-_ZmAuTzvRHFg
references: []
---

# GitLab /users/sign_in 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TGZmXioHQx4idFj_8hpUPt8LNjczJdAgP3-koMdVgMY4xZEKTrrkhh79JThANzCvvor3A7zmPayFi-_ZmAuTzvRHFg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：默认口令,两高一弱
- **影响产品**：GitLab
- **收录日期**：2024-10-25
- **PoC 状态**：Not yet public

## 描述

GitLab 是一个用于仓库管理系统的开源项目，使用Git作为代码管理工具，并在此基础上搭建起来的Web服务。安装方法是参考GitLab在GitHub上的Wiki页面。Gitlab是被广泛使用的基于git的开源代码管理平台, 基于Ruby on Rails构建, 主要针对软件开发过程中产生的代码和文档进行管理, Gitlab主要针对group和project两个维度进行代码和文档管理, 其中group是群组, project是工程项目, 一个group可以管理多个project, 可以理解为一个群组中有多项软件开发任务, 而一个project中可能包含多个branch, 意为每个项目中有多个分支, 分支间相互独立, 不同分支可以进行归并

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
