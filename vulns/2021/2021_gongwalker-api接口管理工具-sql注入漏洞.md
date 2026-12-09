---
title: gongwalker API接口管理工具 SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: gongwalker API接口管理工具
published: '2021-08-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0f3k2uCpkHSv11BbKFl5zUaE_jPOLKMOF08QCiHkhO7PPdDTKSW7ffpDUp6fQIS1W90h3eSHUBohDuDnzPuOIEb_dHRNrEf5WIn5
references:
- https://www.ddpoc.com/DVB-2021-2699.html
---

# gongwalker API接口管理工具 SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0f3k2uCpkHSv11BbKFl5zUaE_jPOLKMOF08QCiHkhO7PPdDTKSW7ffpDUp6fQIS1W90h3eSHUBohDuDnzPuOIEb_dHRNrEf5WIn5) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：gongwalker API接口管理工具
- **收录日期**：2021-08-12
- **PoC 状态**：Not yet public

## 描述

gongwalker API是采用golang基于Gin框架编写的在线API文档管理系统；其致力于快速解决团队内部接口文档的编写、维护、存档，以及减少团队协作开发的沟通成本。该系统v1.1版本存在SQL注入漏洞，攻击者可通过该漏洞获取数据库权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2699.html
