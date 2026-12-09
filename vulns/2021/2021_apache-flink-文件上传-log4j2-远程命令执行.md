---
title: Apache Flink 文件上传 Log4j2 远程命令执行
cve: ''
severity: 严重
type: 远程命令执行
vendor: apache
product: Apache Flink
published: '2021-12-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/GT7-kZu9Emb-DnYd_yMlIGZKGGOrenL1x1f3z3pcdmlfFqpkVwxTWuzdbAKvTK2YcA601BnMB5OYzML-F_QYtHDXdYwBYPKSoxUS-8MY
references:
- https://www.ddpoc.com/DVB-2021-3121.html
---

# Apache Flink 文件上传 Log4j2 远程命令执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GT7-kZu9Emb-DnYd_yMlIGZKGGOrenL1x1f3z3pcdmlfFqpkVwxTWuzdbAKvTK2YcA601BnMB5OYzML-F_QYtHDXdYwBYPKSoxUS-8MY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：Apache Flink
- **收录日期**：2021-12-13
- **PoC 状态**：Not yet public

## 描述

Log4j2是Apache的一个开源项目，该漏洞产生的原因在于Log4j在记录日志的过程中会对日志内容进行判断，如果内容中包含了${，则Log4j会认为此字符属于JNDI远程加载类的地址。ApacheFlink 使用了该项目进行记录日志，攻击者通过构造恶意的代码即可利用该漏洞，从而导致服务器权限丢失

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-3121.html
