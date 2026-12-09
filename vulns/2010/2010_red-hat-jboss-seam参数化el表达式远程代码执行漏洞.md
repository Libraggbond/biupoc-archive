---
title: Red Hat JBoss Seam参数化EL表达式远程代码执行漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: Red Hat
published: '2010-08-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Ug-d9TrjtTLw_69HV8xitbaOxZlSc-mcebUZElchoTtEyrl79H4IwLepTY-ktDv4dfkLieg2GeZt07udvhySpkcaBf8QOxa-U5n1y9qpf86s3uANmNZyFAQ
references:
- https://stack.chaitin.com/vuldb/detail/e30fe7be-f662-41fa-a193-fecf4b10ef06
- https://vulners.com/seebug/SSV:20004
- https://qkl.seebug.org/vuldb/ssvid-20004
- https://cve.imfht.com/poc_detail/a3321d7560adb2c188f3f739d76735391b4a7888
- https://cnpanda.net/codeaudit/759.html
- https://www.acunetix.com/vulnerabilities/web/jboss-seam-framework-remote-code-execution/
- https://access.redhat.com/security/cve/cve-2010-1871
- http://blog.o0o.nu/2010/07/cve-2010-1871-jboss-seam-framework.html
- https://nvd.nist.gov/vuln/detail/CVE-2010-1871
- https://github.com/advisories/GHSA-r6fv-qmrc-3h24
---

# Red Hat JBoss Seam参数化EL表达式远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Ug-d9TrjtTLw_69HV8xitbaOxZlSc-mcebUZElchoTtEyrl79H4IwLepTY-ktDv4dfkLieg2GeZt07udvhySpkcaBf8QOxa-U5n1y9qpf86s3uANmNZyFAQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Red Hat
- **收录日期**：2010-08-05
- **PoC 状态**：Not yet public

## 描述

JBoss Seam是一个Java EE5框架，把JSF与EJB3.0组件合并在一起，从而为开发基于Web的企业应用程序提供一个最新的模式。 JBoss Seam处理某些参数化JBoss EL表达式的方式存在输入过滤漏洞。如果远程攻击者能够诱骗通过认证的JBoss Seam用户访问特制的网页，就可能导致执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/e30fe7be-f662-41fa-a193-fecf4b10ef06
- https://vulners.com/seebug/SSV:20004
- https://qkl.seebug.org/vuldb/ssvid-20004
- https://cve.imfht.com/poc_detail/a3321d7560adb2c188f3f739d76735391b4a7888
- https://cnpanda.net/codeaudit/759.html
- https://www.acunetix.com/vulnerabilities/web/jboss-seam-framework-remote-code-execution/
- https://access.redhat.com/security/cve/cve-2010-1871
- http://blog.o0o.nu/2010/07/cve-2010-1871-jboss-seam-framework.html
- https://nvd.nist.gov/vuln/detail/CVE-2010-1871
- https://github.com/advisories/GHSA-r6fv-qmrc-3h24
