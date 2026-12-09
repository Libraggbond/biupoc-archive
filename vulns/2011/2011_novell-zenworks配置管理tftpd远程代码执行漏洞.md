---
title: Novell ZENworks配置管理TFTPD远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: Novell ZENworks
published: '2011-02-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fsxw9wk6ydXHLqET8NBOfJKp_bSg2n8V-dYDQS40EA6KvHg0IwSO8DWYOZ80FKSpMn-r_qsIu_SawKAMqSm0I-CKIamG_6gzUrm9yWetc0BD1R4
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2011-0682
- https://www.nsfocus.net/vulndb/16466
- https://support.microfocus.com/kb/doc.php?id=7007896
- https://www.zerodayinitiative.com/advisories/zdi-11-089
- https://www.cvedetails.com/cve/CVE-2010-4323/
- https://www.hkcert.org/security-bulletin/novell-zenworks-configuration-management-tftp-remote-heap-overflow-vulnerability
- https://advisories.checkpoint.com/defense/advisories/public/2011/cpai-2011-071.html/
- https://www.exploit-db.com/exploits/16191
- https://seclists.org/fulldisclosure/2011/Feb/399
- https://www.hkcert.org/tc/security-bulletin/novell-zenworks-configuration-management-tftp-remote-heap-overflow-vulnerability
---

# Novell ZENworks配置管理TFTPD远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fsxw9wk6ydXHLqET8NBOfJKp_bSg2n8V-dYDQS40EA6KvHg0IwSO8DWYOZ80FKSpMn-r_qsIu_SawKAMqSm0I-CKIamG_6gzUrm9yWetc0BD1R4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Novell ZENworks
- **收录日期**：2011-02-19
- **PoC 状态**：Not yet public

## 描述

Novell ZENworks Configuration Management是一款帮助客户降低IT拥有成本的桌面管理软件。 默认监听UDP 69端口的novell-tftp.exe组件存在基于堆的缓冲区溢出漏洞，当处理请求时，进程没有对用户提供的数据进行任何检查，拷贝堆中固定长度缓冲区时可触发缓冲区溢出，远程攻击者可以借助超长TFTP请求执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2011-0682
- https://www.nsfocus.net/vulndb/16466
- https://support.microfocus.com/kb/doc.php?id=7007896
- https://www.zerodayinitiative.com/advisories/zdi-11-089
- https://www.cvedetails.com/cve/CVE-2010-4323/
- https://www.hkcert.org/security-bulletin/novell-zenworks-configuration-management-tftp-remote-heap-overflow-vulnerability
- https://advisories.checkpoint.com/defense/advisories/public/2011/cpai-2011-071.html/
- https://www.exploit-db.com/exploits/16191
- https://seclists.org/fulldisclosure/2011/Feb/399
- https://www.hkcert.org/tc/security-bulletin/novell-zenworks-configuration-management-tftp-remote-heap-overflow-vulnerability
