---
title: uc_httpd-本地文件包含遍历
cve: ''
severity: 高危
type: 目录遍历
vendor: apache
product: HTTP
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Jnk0UlXco4VArTp79ZDqmBG1Dh2hJGzgduQ8Jr5_LZs8X28ksH6Xd1fYsQszgzZOuazfdF4-xgLeSwC5
references:
- https://www.ddpoc.com/DVB-2021-1594.html
---

# uc_httpd-本地文件包含遍历

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Jnk0UlXco4VArTp79ZDqmBG1Dh2hJGzgduQ8Jr5_LZs8X28ksH6Xd1fYsQszgzZOuazfdF4-xgLeSwC5) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：目录遍历
- **影响产品**：HTTP
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】uc_httpd 【漏洞描述】 直接访问攻击者想要的敏感数据，包括配置文件、日志、源代码等，配合其它漏洞的综合利用，攻击者可以轻易的获取更高的权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1594.html
