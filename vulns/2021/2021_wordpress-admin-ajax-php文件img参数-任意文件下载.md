---
title: wordpress admin-ajax.php文件img参数-任意文件下载
cve: ''
severity: 低危
type: 任意文件下载
vendor: wordpress
product: WordPress
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/iQed-9Mbmr1HzW06j5_JQlSyKcrtXYj2B0bIj0v_V_7dihQ372IBJj7x0Van4XvH3fnE0aJsdAlLYhSkh5_qFWUqvL8Du0YFZyx5pFUWaxI
references:
- https://www.ddpoc.com/DVB-2021-1687.html
---

# wordpress admin-ajax.php文件img参数-任意文件下载

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iQed-9Mbmr1HzW06j5_JQlSyKcrtXYj2B0bIj0v_V_7dihQ372IBJj7x0Van4XvH3fnE0aJsdAlLYhSkh5_qFWUqvL8Du0YFZyx5pFUWaxI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：任意文件下载
- **影响产品**：WordPress
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】wordpress 【漏洞描述】wordpress的多个插件/wp-admin/admin-ajax.php文件img参数存在任意文件下载漏洞，攻击者可以下载任意文件，比如下载数据库配置文件，可以导致黑客顺利进入数据库或者系统的敏感信息。导致网站或者服务器沦陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1687.html
