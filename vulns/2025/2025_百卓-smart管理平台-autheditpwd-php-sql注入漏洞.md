---
title: 百卓-Smart管理平台 /autheditpwd.php SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 百卓Smart管理平台
published: '2025-01-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/AZetBADl0QsxUDzMeYbb7Ol7BAzXV4mbrS9OTJLK3FpBAMOFluiFpAxDrrY5cuUdkNL8Z0AswkW-Xpw4bOozcoasabpomUfoDKkMP-pBbXSJd12q
references:
- https://mrxn.net/jswz/baizhuosmart-autheditpwd-sqli.html
- https://blog.csdn.net/m0_64366018/article/details/135602512
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://mrxn.net/record/202501
---

# 百卓-Smart管理平台 /autheditpwd.php SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AZetBADl0QsxUDzMeYbb7Ol7BAzXV4mbrS9OTJLK3FpBAMOFluiFpAxDrrY5cuUdkNL8Z0AswkW-Xpw4bOozcoasabpomUfoDKkMP-pBbXSJd12q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：百卓Smart管理平台
- **收录日期**：2025-01-16
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/baizhuosmart-autheditpwd-sqli.html
- https://blog.csdn.net/m0_64366018/article/details/135602512
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://mrxn.net/record/202501
