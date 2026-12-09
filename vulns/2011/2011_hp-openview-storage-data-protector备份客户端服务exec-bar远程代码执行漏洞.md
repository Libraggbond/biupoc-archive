---
title: HP OpenView Storage Data Protector备份客户端服务EXEC_BAR远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: ''
product: HP OpenView Storage Data Protector
published: '2011-05-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Cxyo8LWcAu3AkG41LOwF2dSRTiy01nCsrSdkNIbJsB_qJrI1YnMm7sv37xpWiLvhUUIlJqI-X-GtwUVXBvHrsZuIWbfv6q0Zo0K0ujnFZd6nZ7g7PpctXZaD5pMSqDq4CP-B6QLKqXOeCeRQQmrxfcGC
references:
- https://avd.aliyun.com/detail?id=AVD-2011-1729
- https://www.hkcert.org/tc/security-bulletin/hp-openview-storage-data-protector-code-execution-vulnerabilities
- https://seclists.org/bugtraq/2011/Apr/285
- https://pentest-tools.com/vulnerabilities-exploits/hp-openview-storage-data-protector-multiple-vulnerabilities_9343
- https://www.cvedetails.com/cve/CVE-2013-2347/
- https://www.hkcert.org/security-bulletin/hp-openview-storage-data-protector-remote-code-execution-vulnerability
- https://my.saintcorporation.com/cgi-bin/exploit_info/hp_data_protector_omniinet_exec_bar
- https://nvd.nist.gov/vuln/detail/CVE-2011-1728
- https://www.exploit-db.com/exploits/31689
- https://www.rapid7.com/db/modules/exploit/windows/misc/hp_dataprotector_exec_bar/
- https://www.zerodayinitiative.com/advisories/ZDI-14-008/
- https://www.cve.org/CVERecord?id=CVE-2013-2347
- https://support.hpe.com/hpesc/public/docDisplay?docLocale=de_AT&docId=emr_na-c02872182
---

# HP OpenView Storage Data Protector备份客户端服务EXEC_BAR远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Cxyo8LWcAu3AkG41LOwF2dSRTiy01nCsrSdkNIbJsB_qJrI1YnMm7sv37xpWiLvhUUIlJqI-X-GtwUVXBvHrsZuIWbfv6q0Zo0K0ujnFZd6nZ7g7PpctXZaD5pMSqDq4CP-B6QLKqXOeCeRQQmrxfcGC) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：HP OpenView Storage Data Protector
- **收录日期**：2011-05-08
- **PoC 状态**：Not yet public

## 描述

HP OpenView Storage Data Protector是美国惠普（HP）公司的一套可扩展的数据管理解决方案。该方案能够实现基于磁盘或磁带的高性能备份和恢复功能，并确保业务连续性、集成惠普存储硬件和管理解决方案。 HP OpenView Storage Data Protector 6.00、6.10和6.11版本中存在基于栈的缓冲区溢出漏洞。此漏洞位于Backup Client Service (OmniInet.exe)中，此服务在TCP端口5555上监听集群中的系统之间的通信。进程没有对栈中固定大小缓冲区里的数据进行足够的边界检查。远程未经认证的攻击者通过向目标发送畸形的EXEC_BAR消息报文利用此漏洞，可最终导致以系统级别的权限执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2011-1729
- https://www.hkcert.org/tc/security-bulletin/hp-openview-storage-data-protector-code-execution-vulnerabilities
- https://seclists.org/bugtraq/2011/Apr/285
- https://pentest-tools.com/vulnerabilities-exploits/hp-openview-storage-data-protector-multiple-vulnerabilities_9343
- https://www.cvedetails.com/cve/CVE-2013-2347/
- https://www.hkcert.org/security-bulletin/hp-openview-storage-data-protector-remote-code-execution-vulnerability
- https://my.saintcorporation.com/cgi-bin/exploit_info/hp_data_protector_omniinet_exec_bar
- https://nvd.nist.gov/vuln/detail/CVE-2011-1728
- https://www.exploit-db.com/exploits/31689
- https://www.rapid7.com/db/modules/exploit/windows/misc/hp_dataprotector_exec_bar/
- https://www.zerodayinitiative.com/advisories/ZDI-14-008/
- https://www.cve.org/CVERecord?id=CVE-2013-2347
- https://support.hpe.com/hpesc/public/docDisplay?docLocale=de_AT&docId=emr_na-c02872182
