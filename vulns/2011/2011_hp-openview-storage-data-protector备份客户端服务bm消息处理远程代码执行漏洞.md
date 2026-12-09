---
title: HP OpenView Storage Data Protector备份客户端服务bm消息处理远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: ''
product: HP OpenView Storage Data Protector
published: '2011-05-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/iS5SR1OsWefudPAjvbGtD3oA5I-lw6h8dRQz8l_CbJd-DdhoVGczCQq0_K-WId54c7RONyKer2Jq_DMIiqFhqgx2GF0bm6F1ExHTDKukYmH0sEBGACazYfmdL78MIdAJ_dxfYriWYKT-ljZ3K9-sf-K3Gz9F3Jsx
references:
- https://avd.aliyun.com/detail?id=AVD-2011-1735
- https://www.hkcert.org/tc/security-bulletin/hp-openview-storage-data-protector-code-execution-vulnerabilities
- https://zone.ci/aliyun/ali_nvd/214993.html
- https://support.hpe.com/hpesc/public/docDisplay?docLocale=de_AT&docId=emr_na-c02872182
- https://cve.imfht.com/detail/CVE-2011-1864
- https://www.cnvd.org.cn/flaw/show/CNVD-2014-00080
- https://www.tenablecloud.cn/plugins/nessus/66849
- https://www.hkcert.org/security-bulletin/hp-openview-storage-data-protector-remote-code-execution-vulnerability
- https://github.com/advisories/GHSA-89x3-hvxc-fwcx
- https://exchange.xforce.ibmcloud.com/vulnerabilities/28348
- https://www.nsfocus.net/vulndb/16414
- https://www.cve.org/CVERecord?id=CVE-2011-1735
- https://www.tenable.com/security/research/tra-2009-04
- https://www.zerodayinitiative.com/advisories/ZDI-14-007/
- https://www.exploit-db.com/exploits/32164
- https://nvd.nist.gov/vuln/detail/CVE-2014-2623
- https://seclists.org/bugtraq/2011/Apr/287
---

# HP OpenView Storage Data Protector备份客户端服务bm消息处理远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iS5SR1OsWefudPAjvbGtD3oA5I-lw6h8dRQz8l_CbJd-DdhoVGczCQq0_K-WId54c7RONyKer2Jq_DMIiqFhqgx2GF0bm6F1ExHTDKukYmH0sEBGACazYfmdL78MIdAJ_dxfYriWYKT-ljZ3K9-sf-K3Gz9F3Jsx) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：HP OpenView Storage Data Protector
- **收录日期**：2011-05-08
- **PoC 状态**：Not yet public

## 描述

HP OpenView Storage Data Protector是美国惠普（HP）公司的一套可扩展的数据管理解决方案。该方案能够实现基于磁盘或磁带的高性能备份和恢复功能，并确保业务连续性、集成惠普存储硬件和管理解决方案。 HP OpenView Storage Data Protector存在基于栈的缓冲区溢出漏洞。由于在TCP端口5555上监听集群中系统之间的通信时，进程没有对栈中固定大小缓冲区里的数据进行足够的边界检查，导致远程攻击者通过向目标发送畸形的bm消息报文来利用此漏洞。成功利用该漏洞可导致攻击者以系统级别的权限执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2011-1735
- https://www.hkcert.org/tc/security-bulletin/hp-openview-storage-data-protector-code-execution-vulnerabilities
- https://zone.ci/aliyun/ali_nvd/214993.html
- https://support.hpe.com/hpesc/public/docDisplay?docLocale=de_AT&docId=emr_na-c02872182
- https://cve.imfht.com/detail/CVE-2011-1864
- https://www.cnvd.org.cn/flaw/show/CNVD-2014-00080
- https://www.tenablecloud.cn/plugins/nessus/66849
- https://www.hkcert.org/security-bulletin/hp-openview-storage-data-protector-remote-code-execution-vulnerability
- https://github.com/advisories/GHSA-89x3-hvxc-fwcx
- https://exchange.xforce.ibmcloud.com/vulnerabilities/28348
- https://www.nsfocus.net/vulndb/16414
- https://www.cve.org/CVERecord?id=CVE-2011-1735
- https://www.tenable.com/security/research/tra-2009-04
- https://www.zerodayinitiative.com/advisories/ZDI-14-007/
- https://www.exploit-db.com/exploits/32164
- https://nvd.nist.gov/vuln/detail/CVE-2014-2623
- https://seclists.org/bugtraq/2011/Apr/287
