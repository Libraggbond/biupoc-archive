---
title: Cisco Industrial Ethernet 3000系列交换机硬编码SNMP团体名漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: cisco
product: Cisco Industrial Ethernet 3000交换机
published: '2010-07-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/AVZ0sjWdLHrs3bI17EP8ixrNZN1Gi428IVLRG7NhgBpfe1a4cr6OPB5Lx15prAbJnnc5GTZ2DbnJ3bsDTdiiYajatKBvHNyMx58TNrVvSq0a-MI6SU3g8fMMXnKEN9AEe0guqA
references:
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-20100707-snmp.html
- https://avd.aliyun.com/product?prod=industrial_ethernet_3000
- https://cve.imfht.com/detail/CVE-2010-1574?lang=en
- https://www.kb.cert.org/vuls/id/732671
- https://www.cve.org/CVERecord?id=CVE-2010-1574
- https://vuldb.com/?id.4154
- https://vulners.com/cve/CVE-2010-1574
- https://news.softpedia.com/news/Serious-Cisco-3000-Series-Switches-Vulnerability-Will-Be-Fixed-in-August-147640.shtml
---

# Cisco Industrial Ethernet 3000系列交换机硬编码SNMP团体名漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AVZ0sjWdLHrs3bI17EP8ixrNZN1Gi428IVLRG7NhgBpfe1a4cr6OPB5Lx15prAbJnnc5GTZ2DbnJ3bsDTdiiYajatKBvHNyMx58TNrVvSq0a-MI6SU3g8fMMXnKEN9AEe0guqA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Cisco Industrial Ethernet 3000交换机
- **收录日期**：2010-07-09
- **PoC 状态**：Not yet public

## 描述

Cisco Industrial Ethernet 3000系列是交换机产品家族，可为严酷环境提供强健的且简单易用的安全基础架构。 运行Cisco IOS Software 12.2(52)SE或12.2(52)SE1版本的Cisco Industrial Ethernet 3000系列交换机中存在硬编码的SNMP团体名snmp-server community public RO和snmp-server community private RW，远程用户可以利用上述凭据登录获得对设备的完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-20100707-snmp.html
- https://avd.aliyun.com/product?prod=industrial_ethernet_3000
- https://cve.imfht.com/detail/CVE-2010-1574?lang=en
- https://www.kb.cert.org/vuls/id/732671
- https://www.cve.org/CVERecord?id=CVE-2010-1574
- https://vuldb.com/?id.4154
- https://vulners.com/cve/CVE-2010-1574
- https://news.softpedia.com/news/Serious-Cisco-3000-Series-Switches-Vulnerability-Will-Be-Fixed-in-August-147640.shtml
