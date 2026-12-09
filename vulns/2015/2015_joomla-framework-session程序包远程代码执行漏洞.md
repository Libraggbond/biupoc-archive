---
title: Joomla! Framework Session程序包远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: joomla
product: Joomla
published: '2015-12-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/lbGO35IbjABFTV6aT8kJbF8bBwwRK4RulgnrDWIdWh8m_sBzx7avbCHYbuzo4USxJLauBRGhFLjVmUx-GYp13b_0z5yC2lMOf9zRmVQghYN6mqc
references:
- https://developer.joomla.org/component/content/article/637-20151205-session-remote-code-execution-vulnerability.html
- https://www.leavesongs.com/PENETRATION/joomla-unserialize-code-execute-vulnerability.html
- https://nvd.nist.gov/vuln/detail/cve-2015-8566
- https://developer.joomla.org/security-centre/630-20151214-core-remote-code-execution-vulnerability.html
- https://blog.sucuri.net/2015/12/remote-command-execution-vulnerability-in-joomla.html
- https://www.acunetix.com/vulnerabilities/web/joomla-remote-code-execution-vulnerability/
- https://cloud.tencent.com/developer/article/1717680
- https://www.miggo.io/vulnerability-database/cve/CVE-2015-8566
- https://nvd.nist.gov/vuln/detail/cve-2015-8562
- https://github.com/Threekiii/Awesome-POC/blob/master/CMS%E6%BC%8F%E6%B4%9E/Joomla%20%E7%9B%AE%E5%BD%95%E9%81%8D%E5%8E%86%E5%8F%8A%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%20CVE-2021-23132.md
---

# Joomla! Framework Session程序包远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lbGO35IbjABFTV6aT8kJbF8bBwwRK4RulgnrDWIdWh8m_sBzx7avbCHYbuzo4USxJLauBRGhFLjVmUx-GYp13b_0z5yC2lMOf9zRmVQghYN6mqc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Joomla
- **收录日期**：2015-12-17
- **PoC 状态**：Not yet public

## 描述

Joomla! Framework是美国Open Source Matters团队开发的一套使用PHP编写Web应用程序框架。Session是其中的一个用于会话层的包。 Joomla! Framework Session程序包1.3.1之前1.x版本中存在安全漏洞。远程攻击者可借助会话值利用该漏洞执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://developer.joomla.org/component/content/article/637-20151205-session-remote-code-execution-vulnerability.html
- https://www.leavesongs.com/PENETRATION/joomla-unserialize-code-execute-vulnerability.html
- https://nvd.nist.gov/vuln/detail/cve-2015-8566
- https://developer.joomla.org/security-centre/630-20151214-core-remote-code-execution-vulnerability.html
- https://blog.sucuri.net/2015/12/remote-command-execution-vulnerability-in-joomla.html
- https://www.acunetix.com/vulnerabilities/web/joomla-remote-code-execution-vulnerability/
- https://cloud.tencent.com/developer/article/1717680
- https://www.miggo.io/vulnerability-database/cve/CVE-2015-8566
- https://nvd.nist.gov/vuln/detail/cve-2015-8562
- https://github.com/Threekiii/Awesome-POC/blob/master/CMS%E6%BC%8F%E6%B4%9E/Joomla%20%E7%9B%AE%E5%BD%95%E9%81%8D%E5%8E%86%E5%8F%8A%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%20CVE-2021-23132.md
