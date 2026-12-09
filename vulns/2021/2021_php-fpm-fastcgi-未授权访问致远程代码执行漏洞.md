---
title: PHP-FPM Fastcgi 未授权访问致远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: php
product: PHP
published: '2021-03-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qxOwNJgGopeBA5Ma4Q8qViqqczSfkXMoo92Ws1FKun4xLiSDcUlCfJ-hIar0wIL4f1hvRRWZpUSmB-MQOosKVfqhB2cNttBQumkpIrU1piUZlwzWUw
references:
- https://stack.chaitin.com/vuldb/detail/24bc0abd-9a4b-46a4-bb24-57cd6514677b
---

# PHP-FPM Fastcgi 未授权访问致远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qxOwNJgGopeBA5Ma4Q8qViqqczSfkXMoo92Ws1FKun4xLiSDcUlCfJ-hIar0wIL4f1hvRRWZpUSmB-MQOosKVfqhB2cNttBQumkpIrU1piUZlwzWUw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：PHP
- **收录日期**：2021-03-11
- **PoC 状态**：Not yet public

## 描述

PHP-FPM 未授权访问指的是 FastCGI Process Manager 软件默认监听 9000 端口，如果该端口对外开放，未授权用户将可以通过这个端口执行任意 PHP 代码。攻击者利用该漏洞可以在服务器上执行任意的攻击代码，窃取服务器上的敏感信息甚至通过系统提权方式控制服务器，危害十分严重。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/24bc0abd-9a4b-46a4-bb24-57cd6514677b
