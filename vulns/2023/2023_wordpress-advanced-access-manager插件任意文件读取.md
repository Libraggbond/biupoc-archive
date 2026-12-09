---
title: wordpress Advanced-Access-Manager插件任意文件读取
cve: ''
severity: 高危
type: 任意文件读取
vendor: wordpress
product: WordPress
published: '2023-07-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/60JsjKau4S9znwLYC5KX9JzPoGoxvzqxWdXCPKWp15OoUSdx62eM5R00746FRP2rubWPibKksNOGY6TzlJF2q5AQ9jpkSTKTsP-w65tng-0
references:
- https://www.ddpoc.com/DVB-2023-4716.html
---

# wordpress Advanced-Access-Manager插件任意文件读取

> 数据来源：[BiuPoC](https://poc.biu.life/ti/60JsjKau4S9znwLYC5KX9JzPoGoxvzqxWdXCPKWp15OoUSdx62eM5R00746FRP2rubWPibKksNOGY6TzlJF2q5AQ9jpkSTKTsP-w65tng-0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取
- **影响产品**：WordPress
- **收录日期**：2023-07-10
- **PoC 状态**：Not yet public

## 描述

wordpress的Advanced-Access-Manager插件在 5.9.8.1及以下版本中容易受到未经身份验证的任意文件读取的影响。这允许未经身份验证的攻击者读取服务器上的任何文件，包括敏感文件，例如 wp-config.php。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-4716.html
