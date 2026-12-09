---
title: ray-project存在本地文件包含漏洞
cve: ''
severity: 高危
type: 本地文件包含
vendor: ''
product: ray-project
published: '2023-11-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/z7Eso55aus1SgGn7r8uTlEMlRwDgDGtebFxYTh8RYTPcJceZldgRARhLxPnCoR8CNrJ9eko24S1DMbLHIlcxYPFSHaA
references:
- https://www.ddpoc.com/DVB-2023-5488.html
---

# ray-project存在本地文件包含漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/z7Eso55aus1SgGn7r8uTlEMlRwDgDGtebFxYTh8RYTPcJceZldgRARhLxPnCoR8CNrJ9eko24S1DMbLHIlcxYPFSHaA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：本地文件包含
- **影响产品**：ray-project
- **收录日期**：2023-11-17
- **PoC 状态**：Not yet public

## 描述

Ray 是用于扩展 AI 和 Python 应用程序的统一框架，本地文件包含允许远程攻击者进行未经身份验证的 API 调用并读取系统上的任何文件

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-5488.html
