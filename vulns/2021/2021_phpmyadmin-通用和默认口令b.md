---
title: phpMyAdmin-通用和默认口令B
cve: ''
severity: 中危
type: 弱口令
vendor: php
product: PHP
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/m6p-gMJf4ugnLpbAXqljF2CWS78hJHBQifDs2VMND90XRvmOGtXPAHlU43_Ciouychu-LM2bBnSIKTpX
references:
- https://www.ddpoc.com/DVB-2021-1918.html
---

# phpMyAdmin-通用和默认口令B

> 数据来源：[BiuPoC](https://poc.biu.life/ti/m6p-gMJf4ugnLpbAXqljF2CWS78hJHBQifDs2VMND90XRvmOGtXPAHlU43_Ciouychu-LM2bBnSIKTpX) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：弱口令
- **影响产品**：PHP
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】phpMyAdmin 【漏洞描述】phpMyAdmin在基于探针、一键集成环境中，如PhpStudy、LANMP等，通过默认密码或者通用密码可登录到phpmyadmin系统后台，获得数据库的root权限进行增删改查等高危操作，甚至可入侵服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1918.html
