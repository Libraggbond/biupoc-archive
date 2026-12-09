---
title: WeiPHP Notice/index接口处存在代码执行漏洞
cve: ''
severity: 高危
type: SQL注入,远程命令执行
vendor: php
product: PHP
published: '2024-03-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uRDnIlPfayHIS3aILPuf2Xzy2zfEB-xcIT9ndxZ3Rd6Trsmdh5_xuEmCogHSezzXy4_UBos2yScZ9y7UQnnIkOIoiqR2VblF3Yy34_ymkg
references:
- https://www.ddpoc.com/DVB-2024-6396.html
---

# WeiPHP Notice/index接口处存在代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uRDnIlPfayHIS3aILPuf2Xzy2zfEB-xcIT9ndxZ3Rd6Trsmdh5_xuEmCogHSezzXy4_UBos2yScZ9y7UQnnIkOIoiqR2VblF3Yy34_ymkg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,远程命令执行
- **影响产品**：PHP
- **收录日期**：2024-03-12
- **PoC 状态**：Not yet public

## 描述

WeiPHP Notice/index接口处存在远程代码执行漏洞，恶意攻击者可能会利用此漏洞执行恶意命令，可能会导致敏感信息泄露或者服务器失陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6396.html
