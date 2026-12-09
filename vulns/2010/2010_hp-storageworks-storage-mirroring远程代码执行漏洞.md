---
title: HP StorageWorks Storage Mirroring远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: ''
product: HP StorageWorks Storage Mirroring
published: '2010-12-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/O-ks-voGGUttZEFjKG02fqg4KKVlw5iwj0ZebIWfA0hPcOi1eTKcMGUB-UZ2zeeK6B2gu3GyGUtMMBLSlxTLRBjpQsoN0BucvCwggtk
references:
- https://www.zerodayinitiative.com/advisories/zdi-08-034/
- https://nvd.nist.gov/vuln/detail/CVE-2008-1661
- https://nvd.nist.gov/vuln/detail/CVE-2010-4116
- https://www.cvedetails.com/cve/CVE-2008-1661/
- https://support.hpe.com/hpesc/public/docDisplay?docId=c01362558
- https://www.zerodayinitiative.com/advisories/ZDI-10-293/
- https://nvd.nist.gov/vuln/detail/CVE-2009-0718
- https://exchange.xforce.ibmcloud.com/vulnerabilities/59099
- https://www.exploit-db.com/exploits/5738
- http://202.112.51.190:8080/vuln/VHN-326706
---

# HP StorageWorks Storage Mirroring远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/O-ks-voGGUttZEFjKG02fqg4KKVlw5iwj0ZebIWfA0hPcOi1eTKcMGUB-UZ2zeeK6B2gu3GyGUtMMBLSlxTLRBjpQsoN0BucvCwggtk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：HP StorageWorks Storage Mirroring
- **收录日期**：2010-12-22
- **PoC 状态**：Not yet public

## 描述

HP StorageWorks Storage Mirroring存储镜像软件是一款基于主机的连续存储备份解决方案。 HP StorageWorks Storage Mirroring是防止因为失败、错误或灾难导致丢失数据的基于主机的复制恢复和企业故障转移解决方案。HP StorageWorks Storage Mirroring在实现上存在漏洞，该漏洞位于DoubleTake.exe组件中，默认在TCP端口6320上监听。在处理进入的报文时，进程将用户提供的任意数据副本的长度视为堆上固定长度的缓冲区。远程攻击者可利用此漏洞以SYSTEM用户权限执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.zerodayinitiative.com/advisories/zdi-08-034/
- https://nvd.nist.gov/vuln/detail/CVE-2008-1661
- https://nvd.nist.gov/vuln/detail/CVE-2010-4116
- https://www.cvedetails.com/cve/CVE-2008-1661/
- https://support.hpe.com/hpesc/public/docDisplay?docId=c01362558
- https://www.zerodayinitiative.com/advisories/ZDI-10-293/
- https://nvd.nist.gov/vuln/detail/CVE-2009-0718
- https://exchange.xforce.ibmcloud.com/vulnerabilities/59099
- https://www.exploit-db.com/exploits/5738
- http://202.112.51.190:8080/vuln/VHN-326706
