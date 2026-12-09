---
title: Pivotal Software Spring Framework 目录遍历漏洞
cve: ''
severity: 中危
type: 目录遍历
vendor: spring
product: Pivotal Software Spring Framework
published: '2023-12-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TRuveJCZAojTdWvvfJxdXVw-HCdjRyKV5FRGgq1vNOCnaVgYFRWjWWhvBIdN_KTl5rd_bxY7QrjgygbsgVb0s6hkoVX3xZK8wFx84ds
references:
- https://gobysec.net/updates#Pivotal
---

# Pivotal Software Spring Framework 目录遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TRuveJCZAojTdWvvfJxdXVw-HCdjRyKV5FRGgq1vNOCnaVgYFRWjWWhvBIdN_KTl5rd_bxY7QrjgygbsgVb0s6hkoVX3xZK8wFx84ds) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：目录遍历
- **影响产品**：Pivotal Software Spring Framework
- **收录日期**：2023-12-22
- **PoC 状态**：Not yet public

## 描述

Pivotal Spring Framework 是美国 Pivotal Software 公司的一套开源的Java、Java EE 应用程序框架。该框架可帮助开发人员构建高质量的应用。&nbsp;Pivotal Spring Framework 存在目录遍历漏洞，攻击者可以利用这个漏洞获取到任何在文件系统上对 Spring web 应用程序进程可访问的文件。这可能会导致敏感信息的泄露，从而对系统的安全性造成威胁。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Pivotal
