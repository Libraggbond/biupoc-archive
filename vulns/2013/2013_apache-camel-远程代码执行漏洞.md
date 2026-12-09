---
title: Apache Camel 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: apache
product: Apache Camel
published: '2013-10-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4lvBZXSADE_gw7ASq6Noz8UKrahvRVWLOvm2RW6V0kc7yamvGZ3_0ChgP0DVdLDHoQuu2W6JxytcQzJqkjuqTw
references:
- https://avd.aliyun.com/detail?id=AVD-2026-40860
- https://gitcode.csdn.net/69f8a92a54b52172bc71c92e.html
- https://nvd.nist.gov/vuln/detail/CVE-2026-33453
- https://www.offsec.com/blog/cve-2025-27636/
- https://camel.apache.org/security/
---

# Apache Camel 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4lvBZXSADE_gw7ASq6Noz8UKrahvRVWLOvm2RW6V0kc7yamvGZ3_0ChgP0DVdLDHoQuu2W6JxytcQzJqkjuqTw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Apache Camel
- **收录日期**：2013-10-05
- **PoC 状态**：Not yet public

## 描述

Apache Camel是美国阿帕奇（Apache）软件基金会的一套开源的基于Enterprise Integration Pattern(企业整合模式，简称EIP)的集成框架。该框架提供企业集成模式的Java对象（POJO）的实现，且通过应用程序接口来配置路由和中介的规则。 Apache Camel中的GenericFileProducer.java文件中存在远程代码执行漏洞，该漏洞源于程序没有正确处理简单的语言表达式。攻击者可利用该漏洞执行任意代码。以下版本受到影响：Apache Camel 2.9.6及之前的版本，2.10.7之前的2.10.0版本，2.11.2之前的2.11.0版本，2.12.0版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2026-40860
- https://gitcode.csdn.net/69f8a92a54b52172bc71c92e.html
- https://nvd.nist.gov/vuln/detail/CVE-2026-33453
- https://www.offsec.com/blog/cve-2025-27636/
- https://camel.apache.org/security/
