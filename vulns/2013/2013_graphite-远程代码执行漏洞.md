---
title: Graphite 远程代码执行漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: graphite_project
product: Graphite
published: '2013-09-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yMf4revqHt5HjP0JW6APVl-DPQdmFzIB90iZlS5GLA-u44TX1U5m4P-vXN2hqjrnEMF9AIG5-CRIRL1R
references:
- https://www.exploit-db.com/exploits/27752
- https://avd.aliyun.com/detail?id=AVD-2013-5093
- https://nvd.nist.gov/vuln/detail/CVE-2013-5093
- http://ceriksen.com/2013/08/20/graphite-remote-code-execution-vulnerability-advisory/
- https://github.com/advisories/GHSA-ch3j-w953-hfcm
- https://www.miggo.io/vulnerability-database/cve/CVE-2013-5093
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:MISC:GRAPHITE-RCE.html
- https://www.rapid7.com/db/modules/exploit/unix/webapp/graphite_pickle_exec/
- https://avd.aliyun.com/detail?id=AVD-2017-18638
- https://www.tenablecloud.cn/plugins/nessus/101020
---

# Graphite 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yMf4revqHt5HjP0JW6APVl-DPQdmFzIB90iZlS5GLA-u44TX1U5m4P-vXN2hqjrnEMF9AIG5-CRIRL1R) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：Graphite
- **收录日期**：2013-09-27
- **PoC 状态**：Not yet public

## 描述

Graphite是一套使用Python语言编写、采用Django框架的企业级开源系统监控工具（数据绘图），它通过第三方工具或插件进行数据收集、统计，最后完成数据绘图。 Graphite 0.9.5至0.9.10版本中的graphite-web中的render/views.py中的renderLocalView函数存在漏洞，该漏洞源于程序不安全地使用了备用Python模块。远程攻击者可借助特制的序列化对象利用该漏洞执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/27752
- https://avd.aliyun.com/detail?id=AVD-2013-5093
- https://nvd.nist.gov/vuln/detail/CVE-2013-5093
- http://ceriksen.com/2013/08/20/graphite-remote-code-execution-vulnerability-advisory/
- https://github.com/advisories/GHSA-ch3j-w953-hfcm
- https://www.miggo.io/vulnerability-database/cve/CVE-2013-5093
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:MISC:GRAPHITE-RCE.html
- https://www.rapid7.com/db/modules/exploit/unix/webapp/graphite_pickle_exec/
- https://avd.aliyun.com/detail?id=AVD-2017-18638
- https://www.tenablecloud.cn/plugins/nessus/101020
