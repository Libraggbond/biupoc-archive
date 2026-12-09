---
title: Apache Roller 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: apache
product: Apache Roller
published: '2013-12-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gtQGQEAbLTf1DKC8_a8LgVZvG-pDRBG43sG199Rf4sASAHF1Ey8JMnfjh27w-Ox8aI1m7ZfoKGgoHAdI73CPBrU
references:
- https://nvd.nist.gov/vuln/detail/CVE-2013-4212
- https://www.blackduck.com/blog/remote-code-execution-apache-roller-via-ognl-injection.html
- https://cve.imfht.com/detail/CVE-2013-4212
- https://www.nsfocus.net/vulndb/25393
- https://avd.aliyun.com/detail?id=AVD-2013-4212
- https://www.exploit-db.com/exploits/29859
- https://www.invicti.com/web-application-vulnerabilities/apache-roller-ognl-injection
---

# Apache Roller 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gtQGQEAbLTf1DKC8_a8LgVZvG-pDRBG43sG199Rf4sASAHF1Ey8JMnfjh27w-Ox8aI1m7ZfoKGgoHAdI73CPBrU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Apache Roller
- **收录日期**：2013-12-08
- **PoC 状态**：Not yet public

## 描述

Apache Roller是美国阿帕奇（Apache）软件基金会的一套功能丰富的多用户博客平台。 Apache Roller 5.0.2之前的版本中的ActionSupport控制器中的getText方法中存在远程代码执行漏洞。远程攻击者可借助特制的参数利用该漏洞执行任意OGNL (Object-Graph Navigation Language) 表达式。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2013-4212
- https://www.blackduck.com/blog/remote-code-execution-apache-roller-via-ognl-injection.html
- https://cve.imfht.com/detail/CVE-2013-4212
- https://www.nsfocus.net/vulndb/25393
- https://avd.aliyun.com/detail?id=AVD-2013-4212
- https://www.exploit-db.com/exploits/29859
- https://www.invicti.com/web-application-vulnerabilities/apache-roller-ognl-injection
