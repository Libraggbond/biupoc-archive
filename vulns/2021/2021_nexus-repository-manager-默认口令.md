---
title: Nexus-Repository-Manager-默认口令
cve: ''
severity: 高危
type: 弱口令
vendor: ''
product: Nexus Repository Manager
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/m7oDuVwRGfLM3F7WDkO3FQIxyhpLosQPfWRwJdrZ-vujUr-QdKxm7vU-CunANn3_2ElWPRh0Brgf8fiXY-0
references:
- https://www.ddpoc.com/DVB-2021-457.html
---

# Nexus-Repository-Manager-默认口令

> 数据来源：[BiuPoC](https://poc.biu.life/ti/m7oDuVwRGfLM3F7WDkO3FQIxyhpLosQPfWRwJdrZ-vujUr-QdKxm7vU-CunANn3_2ElWPRh0Brgf8fiXY-0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：弱口令
- **影响产品**：Nexus Repository Manager
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Nexus-Repository-Manager代码仓库管理系统 【漏洞描述】Nexus-Repository-Manager代码仓库管理系统存在默认口令，攻击者可利用默认口令非法登陆代码仓库，修改系统配置，泄露系统敏感信息，并进行上传下载等操作，可通过对公共库的篡改，甚至植入后门。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-457.html
