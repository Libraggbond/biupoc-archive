---
title: Microsoft DirectX DirectPlay 堆溢出远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: microsoft
product: Tplay
published: '2012-12-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TWWzwuyNv9Vhw0eIWV2UZm4eYU9rCnz-0teoUoADZxNbVzLo07vPW5mJK1bImh14Wc6vX0Fb92nndPElryg1qdC-YojHOsiujvJnMLHLyn17nU0A
references:
- https://nvd.nist.gov/vuln/detail/CVE-2012-1537
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2012/ms12-082
- https://www.cvedetails.com/microsoft-bulletin/MS12-082/
- https://support.microsoft.com/zh-cn/topic/ms12-082-directplay-%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-2012-%E5%B9%B4-12-%E6%9C%88-11-%E6%97%A5-70c1d987-bdaa-3a1e-f9da-c54c2c42425a
- https://www.hkcert.org/security-bulletin/microsoft-windows-directplay-heap-overflow-vulnerability
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=75&id=707
- https://www.h3c.com/cn/d_201212/767858_30003_0.htm
- https://www.tenable.com/plugins/nessus/63229
- https://www.cve.org/CVERecord?id=CVE-2012-1537
---

# Microsoft DirectX DirectPlay 堆溢出远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TWWzwuyNv9Vhw0eIWV2UZm4eYU9rCnz-0teoUoADZxNbVzLo07vPW5mJK1bImh14Wc6vX0Fb92nndPElryg1qdC-YojHOsiujvJnMLHLyn17nU0A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Tplay
- **收录日期**：2012-12-12
- **PoC 状态**：Not yet public

## 描述

Microsoft Windows是美国微软（Microsoft）公司发布的一系列操作系统。 Microsoft Windows XP SP2 and SP3，Windows Server 2003 SP2，Windows Vista SP2，Windows Server 2008 SP2，R2，R2 SP1，Windows 7 Gold SP1，Windows 8，Windows Server 2012版本中的DirectX 9.0至11.1版本中的DirectPlay中存在基于堆缓冲区溢出漏洞。通过特制的Office文档，远程攻击者利用该漏洞执行任意命令。又名‘DirectPlay堆溢出漏洞’。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2012-1537
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2012/ms12-082
- https://www.cvedetails.com/microsoft-bulletin/MS12-082/
- https://support.microsoft.com/zh-cn/topic/ms12-082-directplay-%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-2012-%E5%B9%B4-12-%E6%9C%88-11-%E6%97%A5-70c1d987-bdaa-3a1e-f9da-c54c2c42425a
- https://www.hkcert.org/security-bulletin/microsoft-windows-directplay-heap-overflow-vulnerability
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=75&id=707
- https://www.h3c.com/cn/d_201212/767858_30003_0.htm
- https://www.tenable.com/plugins/nessus/63229
- https://www.cve.org/CVERecord?id=CVE-2012-1537
