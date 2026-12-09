---
title: InduSoft Web Studio ‘CEServer.exe’ 组件远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: ''
product: InduSoft Web Studio
published: '2011-12-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-iVTpTzVbQnO6VBTS4rU3ctc9qgY08gMqUXsNy2bWigZbV2qRH-8ujuqDYw68_GNU1GS82oP79vpRBCjBZ31lw8kxOXdXnIXZd7lnGBwvYfWzl28OP4BQMjDoz9t6c_4
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2011-4895
- https://www.cnvd.org.cn/patchInfo/show/5918
- https://www.secrss.com/articles/2415
- https://cn-sec.com/archives/702270.html
- https://vuldb.com/?id.59583
- https://www.tenable.com/blog/remote-code-execution-in-indusoft-web-studio
- https://www.zerodayinitiative.com/advisories/zdi-11-330/
- https://www.exploit-db.com/exploits/46342
- https://nvd.nist.gov/vuln/detail/CVE-2011-4052
- https://nvd.nist.gov/vuln/detail/CVE-2011-4051
---

# InduSoft Web Studio ‘CEServer.exe’ 组件远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-iVTpTzVbQnO6VBTS4rU3ctc9qgY08gMqUXsNy2bWigZbV2qRH-8ujuqDYw68_GNU1GS82oP79vpRBCjBZ31lw8kxOXdXnIXZd7lnGBwvYfWzl28OP4BQMjDoz9t6c_4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：InduSoft Web Studio
- **收录日期**：2011-12-05
- **PoC 状态**：Not yet public

## 描述

InduSoft Web Studio是美国InduSoft公司的一套图控软件。该软件包含了人机界面（HMI）、数据采集系统（SCADA）和嵌入式控制所需的各种功能模组等。InduSoft Web Studio的CEServer组件在实现上存在远程代码执行漏洞。攻击者可利用该漏洞在受影响的应用程序上下文中执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2011-4895
- https://www.cnvd.org.cn/patchInfo/show/5918
- https://www.secrss.com/articles/2415
- https://cn-sec.com/archives/702270.html
- https://vuldb.com/?id.59583
- https://www.tenable.com/blog/remote-code-execution-in-indusoft-web-studio
- https://www.zerodayinitiative.com/advisories/zdi-11-330/
- https://www.exploit-db.com/exploits/46342
- https://nvd.nist.gov/vuln/detail/CVE-2011-4052
- https://nvd.nist.gov/vuln/detail/CVE-2011-4051
