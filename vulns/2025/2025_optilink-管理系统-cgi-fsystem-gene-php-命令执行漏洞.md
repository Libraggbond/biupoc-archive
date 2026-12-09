---
title: Optilink 管理系统 /cgi/fsystem/gene.php 命令执行漏洞
cve: ''
severity: 高危
type: 命令执行
vendor: ''
product: Optilink管理系统
published: '2025-11-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7kDI4J25kDsX4hJyyVkUZ97D_STTSp60FGq1QcQJGJDF2chsao1zuy4RbqijWu0riDp9c4v673CfvXs06NQiwRtZRpd15j97ioW9Qv8YCk_x9rXVuWu9uns
references:
- https://github.com/emadshanab/goby-poc/blob/main/Optilink-Management-system-gene.php-RCE.json
- https://www.ddpoc.com/DVB-2022-3456.html
- https://github.com/emadshanab/Goby_POC10/blob/main/README.md
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/README.md
- https://mrxn.net/jswz/optilink-cgi-fsystem-gene-2rce.html
---

# Optilink 管理系统 /cgi/fsystem/gene.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7kDI4J25kDsX4hJyyVkUZ97D_STTSp60FGq1QcQJGJDF2chsao1zuy4RbqijWu0riDp9c4v673CfvXs06NQiwRtZRpd15j97ioW9Qv8YCk_x9rXVuWu9uns) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：命令执行
- **影响产品**：Optilink管理系统
- **收录日期**：2025-11-03
- **PoC 状态**：Not yet public

## 描述

Optilink 管理系统的 /cgi/fsystem/gene.php 接口中，olt_name 参数存在命令注入漏洞。攻击者可以通过该漏洞执行任意系统命令并读取结果，可能导致敏感信息泄露、系统控制权被接管等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/emadshanab/goby-poc/blob/main/Optilink-Management-system-gene.php-RCE.json
- https://www.ddpoc.com/DVB-2022-3456.html
- https://github.com/emadshanab/Goby_POC10/blob/main/README.md
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/README.md
- https://mrxn.net/jswz/optilink-cgi-fsystem-gene-2rce.html
