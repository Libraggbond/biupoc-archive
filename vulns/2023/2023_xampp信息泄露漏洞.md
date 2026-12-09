---
title: XAMPP信息泄露漏洞
cve: ''
severity: 中危
type: 信息泄漏
vendor: ''
product: XAMPP
published: '2023-06-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/KMNI9yppBhbc12BLtBy8SESH0b85qF3vPpGlww7wRQf5Du5cjCEBezlQ1SCirNisES8
references:
- https://www.ddpoc.com/DVB-2023-4554.html
---

# XAMPP信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KMNI9yppBhbc12BLtBy8SESH0b85qF3vPpGlww7wRQf5Du5cjCEBezlQ1SCirNisES8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄漏
- **影响产品**：XAMPP
- **收录日期**：2023-06-25
- **PoC 状态**：Not yet public

## 描述

XAMPP是一个把Apache网页服务器与PHP、Perl及MariaDB集合在一起的安装包，允许用户可以在自己的电脑上轻易的创建网页服务器，由于/dashboard/phpinfo.php访问权限控制不严格，攻击者可获取系统敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-4554.html
