---
title: phpecms cms_welcome.php 后台-登录绕过
cve: ''
severity: 高危
type: 认证绕过/未认证
vendor: php
product: PHP
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XdasMY3YMP9Q4sFRuN--ziCWDOJ_SPVmTxOljJ8_Ycp9z9AwYjagGAHYhuGb3SXhRHnV6UNxbtrm6BgC9j_IyXfz5g
references:
- https://www.ddpoc.com/DVB-2021-1348.html
---

# phpecms cms_welcome.php 后台-登录绕过

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XdasMY3YMP9Q4sFRuN--ziCWDOJ_SPVmTxOljJ8_Ycp9z9AwYjagGAHYhuGb3SXhRHnV6UNxbtrm6BgC9j_IyXfz5g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：PHP
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】phpcms 【漏洞描述】登录文件cms_check.php判断如果没有admin_name的cookie就跳登录页面,如果admin_name就不跳转，造成可以伪造cookie进入后台。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1348.html
