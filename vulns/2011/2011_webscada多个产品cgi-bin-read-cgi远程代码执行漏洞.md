---
title: WebSCADA多个产品cgi-bin/read.cgi远程代码执行漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: ''
product: WebSCADA
published: '2011-02-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/U874Esoi1o4xkguikxV8KvtzJ9p9JrjcFQETnI_dhrAgvCixo1UxFPvQqOUzBsCLwdxxInRL2Yi74vX__MxbVA4s3mIPmZkcRNL-duWbqVqW1QxNij4K
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2011-6677
- https://www.exploit-db.com/exploits/34794
- https://nvd.nist.gov/vuln/detail/CVE-2010-4732
- https://cve.imfht.com/detail/CVE-2010-4732?lang=en
---

# WebSCADA多个产品cgi-bin/read.cgi远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/U874Esoi1o4xkguikxV8KvtzJ9p9JrjcFQETnI_dhrAgvCixo1UxFPvQqOUzBsCLwdxxInRL2Yi74vX__MxbVA4s3mIPmZkcRNL-duWbqVqW1QxNij4K) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：WebSCADA
- **收录日期**：2011-02-15
- **PoC 状态**：Not yet public

## 描述

基于IntelliCom NetBiter NB100和NB200平台的WebSCADA WS100和WS200，Easy Connect EC150，Modbus RTU - TCP Gateway MB100，以及Serial Ethernet Server SS100中的cgi-bin/read.cgi中存在漏洞。远程认证管理员可以通过使用config.html 2.conf操作替换包含任意代码的标识页面的GIF图像文件执行这些任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2011-6677
- https://www.exploit-db.com/exploits/34794
- https://nvd.nist.gov/vuln/detail/CVE-2010-4732
- https://cve.imfht.com/detail/CVE-2010-4732?lang=en
