---
title: Microsoft Windows Print Spooler Service 远程代码执行漏洞
cve: ''
severity: 严重
type: 缓冲区溢出
vendor: microsoft
product: Windows
published: '2013-01-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/QJeAe8nVU0jRDcTrkoZs3zFk5t4fJ2jtbktcjfBm0gFF7l_cv9-5tawZrbMVOwhUTRcRY_Q4edEnHK8koKC4zMb9EUBSmFand-KBceeXFJAAQPa2C-lN2lYwMg
references:
- https://nvd.nist.gov/vuln/detail/CVE-2021-34527
- https://portal.msrc.microsoft.com/en-US/security-guidance/advisory/CVE-2021-34527
- https://www.h3c.com/cn/d_202112/1519564_30003_0.htm
- https://hhic.hhu.edu.cn/2021/0702/c13500a226066/page.htm
- https://nic.imust.edu.cn/info/1014/1137.htm
- https://www.huawei.com/cn/psirt/security-advisories/2017/huawei-sa-20171222-01-windows-cn
- https://nosec.org/m/share/4786.html
- https://www.fynu.edu.cn/xxhzx/info/1179/1662.htm
- https://cloud.tencent.com/developer/article/1856613
- https://nsfocusglobal.com/windows-print-spooler-rce-vulnerabilities-cve-2021-1675-cve-2021-34527-mitigation-guide/
- https://en.wikipedia.org/wiki/PrintNightmare
- https://support.microsoft.com/en-us/topic/ms10-061-vulnerability-in-print-spooler-service-could-allow-remote-code-execution-5b97b890-c408-e75c-ed8b-71dcacc1a3ea
- https://www.microsoft.com/en-us/msrc/blog/2021/07/clarified-guidance-for-cve-2021-34527-windows-print-spooler-vulnerability
- https://www.kb.cert.org/vuls/id/383432
---

# Microsoft Windows Print Spooler Service 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QJeAe8nVU0jRDcTrkoZs3zFk5t4fJ2jtbktcjfBm0gFF7l_cv9-5tawZrbMVOwhUTRcRY_Q4edEnHK8koKC4zMb9EUBSmFand-KBceeXFJAAQPa2C-lN2lYwMg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：缓冲区溢出
- **影响产品**：Windows
- **收录日期**：2013-01-10
- **PoC 状态**：Not yet public

## 描述

Microsoft Windows是美国微软（Microsoft）公司发布的一系列操作系统。 Microsoft Windows Server 2008 R2，R2 SP1，Windows 7 Gold，SP1版本中的Print Spooler中存在漏洞。通过一个特制的打印任务，远程攻击者利用该漏洞执行任意代码或导致拒绝服务。又名‘Windows Print Spooler组件漏洞’。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2021-34527
- https://portal.msrc.microsoft.com/en-US/security-guidance/advisory/CVE-2021-34527
- https://www.h3c.com/cn/d_202112/1519564_30003_0.htm
- https://hhic.hhu.edu.cn/2021/0702/c13500a226066/page.htm
- https://nic.imust.edu.cn/info/1014/1137.htm
- https://www.huawei.com/cn/psirt/security-advisories/2017/huawei-sa-20171222-01-windows-cn
- https://nosec.org/m/share/4786.html
- https://www.fynu.edu.cn/xxhzx/info/1179/1662.htm
- https://cloud.tencent.com/developer/article/1856613
- https://nsfocusglobal.com/windows-print-spooler-rce-vulnerabilities-cve-2021-1675-cve-2021-34527-mitigation-guide/
- https://en.wikipedia.org/wiki/PrintNightmare
- https://support.microsoft.com/en-us/topic/ms10-061-vulnerability-in-print-spooler-service-could-allow-remote-code-execution-5b97b890-c408-e75c-ed8b-71dcacc1a3ea
- https://www.microsoft.com/en-us/msrc/blog/2021/07/clarified-guidance-for-cve-2021-34527-windows-print-spooler-vulnerability
- https://www.kb.cert.org/vuls/id/383432
