---
title: vBSEO ‘proc_deutf()’ 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: ''
product: vBSEO
published: '2012-10-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/avtNKHjKqzie7vWEo7FA6OcBBMX91Z8OjgcJIY1GX3vYGTTgJrBN7mFykaXFuGls--27jEjVZp8pvT0A_sf27__cYVWPNdQS8NfaXg
references:
- https://www.exploit-db.com/exploits/18424
- https://www.rapid7.com/db/modules/exploit/multi/http/vbseo_proc_deutf/
- https://pentest-tools.com/vulnerabilities-exploits/vbseo-proc-deutf-remote-code-execution-vulnerability_8460
- https://nvd.nist.gov/vuln/detail/CVE-2012-5223
- https://www.invicti.com/web-application-vulnerabilities/vbseo-3-6-0-php-code-injection
- https://blog.sucuri.net/2015/01/vbseos-vulnerability-leads-to-remote-code-execution.html
- https://www.acunetix.com/vulnerabilities/web/vbseo-3-6-0-php-code-injection/
- https://www.linuxglobal.com/vbulletin-and-vbseo-exploit-attacks-in-the-wild/
---

# vBSEO ‘proc_deutf()’ 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/avtNKHjKqzie7vWEo7FA6OcBBMX91Z8OjgcJIY1GX3vYGTTgJrBN7mFykaXFuGls--27jEjVZp8pvT0A_sf27__cYVWPNdQS8NfaXg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：vBSEO
- **收录日期**：2012-10-02
- **PoC 状态**：Not yet public

## 描述

vBSEO中的includes/functions_vbseocp_abstract.php中的proc_deutf函数中存在远程代码执行漏洞。攻击者可利用此漏洞在受影响应用程序上下文中执行任意代码。vBSEO 3.5.0版本、3.5.1版本、 3.5.2版本和 3.6.0.版本中存在漏洞，其它版本也可能受到影响。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/18424
- https://www.rapid7.com/db/modules/exploit/multi/http/vbseo_proc_deutf/
- https://pentest-tools.com/vulnerabilities-exploits/vbseo-proc-deutf-remote-code-execution-vulnerability_8460
- https://nvd.nist.gov/vuln/detail/CVE-2012-5223
- https://www.invicti.com/web-application-vulnerabilities/vbseo-3-6-0-php-code-injection
- https://blog.sucuri.net/2015/01/vbseos-vulnerability-leads-to-remote-code-execution.html
- https://www.acunetix.com/vulnerabilities/web/vbseo-3-6-0-php-code-injection/
- https://www.linuxglobal.com/vbulletin-and-vbseo-exploit-attacks-in-the-wild/
