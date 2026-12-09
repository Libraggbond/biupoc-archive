---
title: phpMyAdmin setup 目录信息泄露漏洞
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: php
product: PHP
published: '2021-03-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/GBLg5izv-ng0h1MCBFPKCLpt0vTlJAFqR95H-0StfhR5m3tFIy3nIbLjDBMCAIEnN239ckcu4t3JO1AIwMR8Mc8ia_U
references:
- https://stack.chaitin.com/vuldb/detail/ec6a1259-78e8-46df-b143-90dd5666a41a
---

# phpMyAdmin setup 目录信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GBLg5izv-ng0h1MCBFPKCLpt0vTlJAFqR95H-0StfhR5m3tFIy3nIbLjDBMCAIEnN239ckcu4t3JO1AIwMR8Mc8ia_U) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：PHP
- **收录日期**：2021-03-11
- **PoC 状态**：Not yet public

## 描述

phpMyAdmin setup 目录信息泄露漏洞指的是 phpMyAdmin 的 `setup` 目录在配置完成之后并未删除，导致攻击者可以读取其中的配置文件，里面可能含有数据库地址、账号和口令等敏感信息。攻击者可以通过直接访问这个文件触发该漏洞，通过该漏洞泄露的信息，可以获取到 phpMyAdmin 配置信息。一旦服务器开放了数据库的远程连接功能，攻击者就可以利用从配置文件中找到的数据库用户名和密码对远程数据库进行登陆，危险性及其严重。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/ec6a1259-78e8-46df-b143-90dd5666a41a
