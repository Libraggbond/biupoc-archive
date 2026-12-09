---
title: Puppet 序列化属性远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: ''
product: Puppet
published: '2013-03-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/z0_Qzs7GR6Wf2J0gH9IYa3_mH7a7s1LL6gQCOILiCF-0a19IMdmU0N9PEYC5lJvT0TsYgdR-XXHj0B4R4lRKRMT28oYWDk-L6w
references:
- https://cve.imfht.com/detail/CVE-2013-1655
- https://nvd.nist.gov/vuln/detail/CVE-2013-1655
- https://www.tenable.com/plugins/nessus/70662
- https://www.theregister.com/security/2013/06/18/remote-code-execution-vuln-appears-in-puppet/1302151
- https://bugzilla.redhat.com/show_bug.cgi?id=CVE-2013-3567
- https://app.opencve.io/cve/?product=puppet&vendor=puppet
- https://www.cnvd.org.cn/flaw/show/CNVD-2017-28781
- https://nvd.nist.gov/vuln/detail/CVE-2017-2295
- https://bugzilla.redhat.com/show_bug.cgi?id=CVE-2017-2295
- https://www.tenablecloud.cn/plugins/nessus/148406
---

# Puppet 序列化属性远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/z0_Qzs7GR6Wf2J0gH9IYa3_mH7a7s1LL6gQCOILiCF-0a19IMdmU0N9PEYC5lJvT0TsYgdR-XXHj0B4R4lRKRMT28oYWDk-L6w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Puppet
- **收录日期**：2013-03-21
- **PoC 状态**：Not yet public

## 描述

Puppet是美国Puppet实验室的一套基于客户端/服务器（C/S）架构的配置管理工具。该工具可用于管理配置文件、用户、cron任务、软件包、系统服务等。 Puppet 2.7.21之前的2.7.x版本，3.1.1之前的3.1.x版本中存在漏洞。通过与‘序列化属性’有关的向量，远程攻击者利用该漏洞执行任意代码。此漏洞仅影响运行ruby 1.9.3及以上版本的puppet主机用户。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2013-1655
- https://nvd.nist.gov/vuln/detail/CVE-2013-1655
- https://www.tenable.com/plugins/nessus/70662
- https://www.theregister.com/security/2013/06/18/remote-code-execution-vuln-appears-in-puppet/1302151
- https://bugzilla.redhat.com/show_bug.cgi?id=CVE-2013-3567
- https://app.opencve.io/cve/?product=puppet&vendor=puppet
- https://www.cnvd.org.cn/flaw/show/CNVD-2017-28781
- https://nvd.nist.gov/vuln/detail/CVE-2017-2295
- https://bugzilla.redhat.com/show_bug.cgi?id=CVE-2017-2295
- https://www.tenablecloud.cn/plugins/nessus/148406
