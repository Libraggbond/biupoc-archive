---
title: HP OpenView Storage Data Protector备份客户端服务omniiaputil消息处理远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: ''
product: HP OpenView Storage Data Protector
published: '2011-05-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/lp4rasO_MUxyHkb3jYL1hOifBZS-1JH-6Mkm7CkBX5TaABCJpEviAZcUTgckghqeRH2w-dWH3xevHJtnoP9QemJSjQI0t1IvA_RqdM1bNZ3jM0XxpUm4vZBE4DMkYlA9Xx3WsT7H0P-epXJsD7sVdFlg2GlP7B62vpYjvsKTFkak
references:
- https://avd.aliyun.com/detail?id=AVD-2011-1734
- https://www.hkcert.org/tc/security-bulletin/hp-openview-storage-data-protector-code-execution-vulnerabilities
- https://www.cnvd.org.cn/flaw/show/CNVD-2014-00080
- https://cve.imfht.com/detail/CVE-2011-1864
- https://www.hkcert.org/security-bulletin/hp-openview-storage-data-protector-remote-code-execution-vulnerability
- https://www.zerodayinitiative.com/advisories/ZDI-11-150/
- https://seclists.org/bugtraq/2011/Apr/291
- https://www.cve.org/CVERecord?id=CVE-2011-1734
- https://cve.imfht.com/detail/CVE-2011-1734?lang=en
- https://www.hkcert.org/security-bulletin/hp-openview-storage-data-protector-code-execution-vulnerabilities
---

# HP OpenView Storage Data Protector备份客户端服务omniiaputil消息处理远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lp4rasO_MUxyHkb3jYL1hOifBZS-1JH-6Mkm7CkBX5TaABCJpEviAZcUTgckghqeRH2w-dWH3xevHJtnoP9QemJSjQI0t1IvA_RqdM1bNZ3jM0XxpUm4vZBE4DMkYlA9Xx3WsT7H0P-epXJsD7sVdFlg2GlP7B62vpYjvsKTFkak) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：HP OpenView Storage Data Protector
- **收录日期**：2011-05-08
- **PoC 状态**：Not yet public

## 描述

HP OpenView Storage Data Protector是美国惠普（HP）公司的一套可扩展的数据管理解决方案。该方案能够实现基于磁盘或磁带的高性能备份和恢复功能，并确保业务连续性、集成惠普存储硬件和管理解决方案。 HP OpenView Storage Data Protector 6.00、6.10和6.11版本中存在基于栈的缓冲区溢出漏洞。此漏洞位于Backup Client Service (OmniInet.exe)中，此服务在TCP端口5555上监听集群中的系统之间的通信。进程没有对栈中固定大小缓冲区里的数据进行足够的边界检查。远程未经鉴定的攻击者通过向目标发送畸形的omniiaputil消息报文利用此漏洞，可最终导致以系统级别的权限执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2011-1734
- https://www.hkcert.org/tc/security-bulletin/hp-openview-storage-data-protector-code-execution-vulnerabilities
- https://www.cnvd.org.cn/flaw/show/CNVD-2014-00080
- https://cve.imfht.com/detail/CVE-2011-1864
- https://www.hkcert.org/security-bulletin/hp-openview-storage-data-protector-remote-code-execution-vulnerability
- https://www.zerodayinitiative.com/advisories/ZDI-11-150/
- https://seclists.org/bugtraq/2011/Apr/291
- https://www.cve.org/CVERecord?id=CVE-2011-1734
- https://cve.imfht.com/detail/CVE-2011-1734?lang=en
- https://www.hkcert.org/security-bulletin/hp-openview-storage-data-protector-code-execution-vulnerabilities
