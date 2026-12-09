---
title: CA Total Defense UNCWS服务management.asmx模块远程代码执行漏洞
cve: ''
severity: 高危
type: 密码学问题
vendor: ''
product: CA Total Defense
published: '2011-04-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Wgp9HEbFYgYYX4gyNR2aLUq43pcTCckfeXpvwa2BD1aeEGLv4xalMgKoK42pLu_yURLHBDSLHkupTBYRW14UUVCBXxnOh8VnOPmrkVOdKsWDT9rr1I9fTQN57K0xRSQQ0jCuCw
references:
- https://nvd.nist.gov/vuln/detail/CVE-2011-1655
- https://cve.imfht.com/detail/CVE-2011-1655?lang=en
- https://www.cve.org/CVERecord?id=CVE-2011-1655
- https://vulnerability.circl.lu/vuln/cve-2011-1655
- https://www.exploit-db.com/exploits/17922
- https://www.snort.org/rule_docs/1-19810
- http://www.dptech.com/index.php?m=content&c=index&a=show&catid=192&id=42&type=fd2&fileurl=/uploadfile/2023/0616/20230616113737559.pdf&filename=%E8%AF%B4%E6%98%8E%E4%B9%A6_DP-IPS2000-IPS-R3.1.309
---

# CA Total Defense UNCWS服务management.asmx模块远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Wgp9HEbFYgYYX4gyNR2aLUq43pcTCckfeXpvwa2BD1aeEGLv4xalMgKoK42pLu_yURLHBDSLHkupTBYRW14UUVCBXxnOh8VnOPmrkVOdKsWDT9rr1I9fTQN57K0xRSQQ0jCuCw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：密码学问题
- **影响产品**：CA Total Defense
- **收录日期**：2011-04-18
- **PoC 状态**：Not yet public

## 描述

Computer Associates Total Defense是集成了反病毒、反间谍、网关安全、主机入侵防护系统等网络安全服务为一体的多层防护系统。 CA Total Defense（TD）SE2之前的r12版本中的Unified Network Control（UNC）Server中存在加密问题漏洞。由于Management Web Service中的management.asmx模块对未明getDBConfigSettings请求发送了明文响应，远程攻击者更容易通过嗅探网络，以提升的权限执行任意代码，完全控制受影响计算机或使UNCWS服务崩溃。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2011-1655
- https://cve.imfht.com/detail/CVE-2011-1655?lang=en
- https://www.cve.org/CVERecord?id=CVE-2011-1655
- https://vulnerability.circl.lu/vuln/cve-2011-1655
- https://www.exploit-db.com/exploits/17922
- https://www.snort.org/rule_docs/1-19810
- http://www.dptech.com/index.php?m=content&c=index&a=show&catid=192&id=42&type=fd2&fileurl=/uploadfile/2023/0616/20230616113737559.pdf&filename=%E8%AF%B4%E6%98%8E%E4%B9%A6_DP-IPS2000-IPS-R3.1.309
