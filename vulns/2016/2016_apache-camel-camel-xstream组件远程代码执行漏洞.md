---
title: Apache Camel camel-xstream组件远程代码执行漏洞
cve: ''
severity: 严重
type: 逻辑漏洞
vendor: apache
product: Apache Camel
published: '2016-02-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/HxICTP8QBBRmmZx29EavgYNxYaQFc_hjUSHCDfxIgiLlhJZxX4TfWs4bJkNAuUbylINimFonRg3jp2Pjqu2DyNanrwth1IMZXAEMALKV0HI
references:
- https://camel.apache.org/security/CVE-2015-5344.html
- https://nvd.nist.gov/vuln/detail/CVE-2015-5344
- https://cve.imfht.com/detail/CVE-2015-5344
- https://github.com/advisories/GHSA-gv5f-cjw9-5vxg
- https://qkl.seebug.org/vuldb/ssvid-61629
---

# Apache Camel camel-xstream组件远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HxICTP8QBBRmmZx29EavgYNxYaQFc_hjUSHCDfxIgiLlhJZxX4TfWs4bJkNAuUbylINimFonRg3jp2Pjqu2DyNanrwth1IMZXAEMALKV0HI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：逻辑漏洞
- **影响产品**：Apache Camel
- **收录日期**：2016-02-04
- **PoC 状态**：Not yet public

## 描述

Apache Camel是美国阿帕奇（Apache）软件基金会的一套开源的基于Enterprise Integration Pattern(企业整合模式，简称EIP)的集成框架。该框架提供企业集成模式的Java对象（POJO）的实现，且通过应用程序接口来配置路由和中介的规则。 Apache Camel 2.15.5之前版本和2.16.1之前2.16.x版本中的camel-xstream组件存在安全漏洞。远程攻击者可借助HTTP请求中特制的序列化的Java对象利用该漏洞执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://camel.apache.org/security/CVE-2015-5344.html
- https://nvd.nist.gov/vuln/detail/CVE-2015-5344
- https://cve.imfht.com/detail/CVE-2015-5344
- https://github.com/advisories/GHSA-gv5f-cjw9-5vxg
- https://qkl.seebug.org/vuldb/ssvid-61629
