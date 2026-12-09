---
title: phpcms系统api.php文件cachefile参数-文件读取漏洞
cve: ''
severity: 低危
type: 任意文件读取
vendor: php
product: PHP
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NduqPleEWVeGQru9gkeu5jMQEmEAR7WQEMtH0jheF30YNdqfyB_MiQB6u0UnWhu1VDVPyOovLGIvaSLNe3ETX-rcdXDNYs7djNmPsYzKHPeaSg
references:
- https://www.ddpoc.com/DVB-2021-499.html
---

# phpcms系统api.php文件cachefile参数-文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NduqPleEWVeGQru9gkeu5jMQEmEAR7WQEMtH0jheF30YNdqfyB_MiQB6u0UnWhu1VDVPyOovLGIvaSLNe3ETX-rcdXDNYs7djNmPsYzKHPeaSg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：任意文件读取
- **影响产品**：PHP
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】PhpCMS 【漏洞描述】PhpCMS系统的api.php文件中getcache的两个参量是可控的，并且没有过滤反斜杠。构造合适的访问链接可以访问到cache文件夹中的配置文件，并读取内容。phpcms是一个优秀的php网站管理系统,php内容管理系统,php新闻系统,php新闻发布系统,php文章系统,php文章管理系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-499.html
