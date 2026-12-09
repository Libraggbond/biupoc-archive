---
title: Puppet和Puppet Enterprise 远程代码执行漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: Puppet和Puppet Enterprise
published: '2013-03-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/g1ydF0hwvDHdCcQVtiHc_0cIMYHWpSzNmV3NGUxySQT2o8Wp3yNcqyDaqN9PXBW3X6vloBxMDiMjlAm-jciSGDIgRsB0FyEhIvE
references:
- https://www.puppet.com/blog/puppet-log4j
- https://www.tenable.com/plugins/nessus/184142
- https://www.theregister.com/security/2013/06/18/remote-code-execution-vuln-appears-in-puppet/1302151
- https://app.opencve.io/cve/?vendor=puppet
- https://www.vulmon.com/searchpage?q=Puppet%20Puppet%20Enterprise&sortby=bydate
- https://vigilance.fr/vulnerabilities/Puppet-Labs-Puppet-Enterprise-912001
- https://gist.github.com/adaburrows/30b66adae705e6cb2bf6
- https://www.sentinelone.com/vulnerability-database/cve-2023-2530/
- https://securityonline.info/cve-2023-2530-orchestrator-remote-code-execution-vulnerability-in-puppet-enterprise/
- https://www.cnvd.org.cn/flaw/show/CNVD-2017-28781
- https://nvd.nist.gov/vuln/detail/CVE-2016-5716
- https://vigilance.fr/vulnerability/Puppet-Enterprise-code-execution-via-Orchestrator-41436
- https://www.puppet.com/security/cve/cve-2023-2530-remote-code-execution-orchestrator
---

# Puppet和Puppet Enterprise 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/g1ydF0hwvDHdCcQVtiHc_0cIMYHWpSzNmV3NGUxySQT2o8Wp3yNcqyDaqN9PXBW3X6vloBxMDiMjlAm-jciSGDIgRsB0FyEhIvE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Puppet和Puppet Enterprise
- **收录日期**：2013-03-21
- **PoC 状态**：Not yet public

## 描述

Puppet是美国Puppet实验室的一套基于客户端/服务器（C/S）架构的配置管理工具。该工具可用于管理配置文件、用户、cron任务、软件包、系统服务等。 Puppet 2.6.18之前的2.6.x版本和Puppet Enterprise 1.2.7之前的1.2.x版本中存在漏洞。通过特制的报告请求，远程认证攻击者利用该漏洞在puppet主机上执行任意代码或启用带有puppet kick的代理。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.puppet.com/blog/puppet-log4j
- https://www.tenable.com/plugins/nessus/184142
- https://www.theregister.com/security/2013/06/18/remote-code-execution-vuln-appears-in-puppet/1302151
- https://app.opencve.io/cve/?vendor=puppet
- https://www.vulmon.com/searchpage?q=Puppet%20Puppet%20Enterprise&sortby=bydate
- https://vigilance.fr/vulnerabilities/Puppet-Labs-Puppet-Enterprise-912001
- https://gist.github.com/adaburrows/30b66adae705e6cb2bf6
- https://www.sentinelone.com/vulnerability-database/cve-2023-2530/
- https://securityonline.info/cve-2023-2530-orchestrator-remote-code-execution-vulnerability-in-puppet-enterprise/
- https://www.cnvd.org.cn/flaw/show/CNVD-2017-28781
- https://nvd.nist.gov/vuln/detail/CVE-2016-5716
- https://vigilance.fr/vulnerability/Puppet-Enterprise-code-execution-via-Orchestrator-41436
- https://www.puppet.com/security/cve/cve-2023-2530-remote-code-execution-orchestrator
