---
title: Puppet 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: ''
product: Puppet
published: '2013-08-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8TYGGNejmHfgwLV_3vi5KI_IfKosxTJhzzQ4i2_IpCrgrP2a8W27A4SBfTZtO1SBIRpM1-k3-CjmdA
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2017-28781
- http://www.h3c.com/cn/d_201711/1045489_30003_0.htm
- https://www.tenablecloud.cn/plugins/nessus/92963
- https://www1.szu.edu.cn/nc/view.asp?id=401
- http://zone.ci/aliyun/ali_nvd/200704.html
- https://www.linuxidc.com/Linux/2013-06/86462.htm
- https://gist.github.com/adaburrows/30b66adae705e6cb2bf6
- https://www.puppet.com/security/cve/pe-console-oct-2016
- https://nvd.nist.gov/vuln/detail/CVE-2013-3567
- https://www.puppet.com/blog/puppet-log4j
---

# Puppet 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8TYGGNejmHfgwLV_3vi5KI_IfKosxTJhzzQ4i2_IpCrgrP2a8W27A4SBfTZtO1SBIRpM1-k3-CjmdA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Puppet
- **收录日期**：2013-08-20
- **PoC 状态**：Not yet public

## 描述

Puppet是美国Puppet实验室的一套基于客户端/服务器（C/S）架构的配置管理工具。该工具可用于管理配置文件、用户、cron任务、软件包、系统服务等。 Puppet 2.7.22之前的2.7.x版本和3.2.2之前的3.2.x版本，Puppet Enterprise 2.8.0及之前的版本中存在安全漏洞。当调用REST API时，程序反序列化不可信客户端的YAML。远程攻击者可借助特制的REST API调用，利用该漏洞实例化任意Ruby类并且执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2017-28781
- http://www.h3c.com/cn/d_201711/1045489_30003_0.htm
- https://www.tenablecloud.cn/plugins/nessus/92963
- https://www1.szu.edu.cn/nc/view.asp?id=401
- http://zone.ci/aliyun/ali_nvd/200704.html
- https://www.linuxidc.com/Linux/2013-06/86462.htm
- https://gist.github.com/adaburrows/30b66adae705e6cb2bf6
- https://www.puppet.com/security/cve/pe-console-oct-2016
- https://nvd.nist.gov/vuln/detail/CVE-2013-3567
- https://www.puppet.com/blog/puppet-log4j
