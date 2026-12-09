---
title: Microsoft Windows Remote Desktop Protocol 远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: microsoft
product: Windows
published: '2015-07-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/g1RR8c0rnQwruohUCCpdQh0Q9jB10q1Bl5DxffBc7QUMgisdRn1pboSTX1QWM_uDYp8ZKgxOKWrdZlgDLFq_gbgtgVv6NRBtFWOi1LU9WSeBIlmKuOJxiCXznrg7
references:
- https://www.cert.org.cn/publish/main/9/2019/20190515134947228198452/20190515134947228198452_.html
- https://www.cnblogs.com/yuzly/p/11485316.html
- https://ti.qianxin.com/advisory/articles/microsoft-windows-rdp-remote-desktop-services-multiple-remote-code-rxecution-vulnerability-notice/
- https://nic.xaut.edu.cn/info/11677/331975.htm
- https://zhuanlan.zhihu.com/p/713690343
- https://xxb.ecust.edu.cn/2019/0909/c10001852a10023066/page.htm
- http://www.sxxdckj.com/cms/a/Microsoft-Windows-Remote-Desktop-Protocol-yuan-cheng-dai-ma-zhi-xing-lou-dong.html
- https://blog.csdn.net/l714417743/article/details/107469667
- https://www.secrss.com/articles/68984
- https://support.microsoft.com/en-us/topic/customer-guidance-for-cve-2019-0708-remote-desktop-services-remote-code-execution-vulnerability-may-14-2019-0624e35b-5f5d-6da7-632c-27066a79262e
- https://nvd.nist.gov/vuln/detail/cve-2019-0708
- https://portal.msrc.microsoft.com/en-US/security-guidance/advisory/CVE-2019-0708
- https://www.ksyun.com/cms/notice/496.html
- https://learn.microsoft.com/en-us/answers/questions/5844275/windows-remote-desktop-services-(rds)-privilege-es
- https://www.rapid7.com/db/vulnerabilities/msft-cve-2019-0708/
---

# Microsoft Windows Remote Desktop Protocol 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/g1RR8c0rnQwruohUCCpdQh0Q9jB10q1Bl5DxffBc7QUMgisdRn1pboSTX1QWM_uDYp8ZKgxOKWrdZlgDLFq_gbgtgVv6NRBtFWOi1LU9WSeBIlmKuOJxiCXznrg7) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Windows
- **收录日期**：2015-07-15
- **PoC 状态**：Not yet public

## 描述

Microsoft Windows是美国微软（Microsoft）公司发布的一系列操作系统。Remote Desktop Protocol（RDP，远程桌面协议）是一个基于Windows系统中的多通道（multi-channel）协议，它能够远程连接和控制服务器或电脑。 Microsoft Windows的远程桌面协议(RDP)（终端）服务处理数据包的方式中存在一个远程执行代码漏洞。攻击者可利用该漏洞造成拒绝远程桌面（终端）服务（DOS），可能允许远程执行代码。以下版本受到影响：Microsoft Windows 7 SP1，Windows 8，Windows Server 2012。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cert.org.cn/publish/main/9/2019/20190515134947228198452/20190515134947228198452_.html
- https://www.cnblogs.com/yuzly/p/11485316.html
- https://ti.qianxin.com/advisory/articles/microsoft-windows-rdp-remote-desktop-services-multiple-remote-code-rxecution-vulnerability-notice/
- https://nic.xaut.edu.cn/info/11677/331975.htm
- https://zhuanlan.zhihu.com/p/713690343
- https://xxb.ecust.edu.cn/2019/0909/c10001852a10023066/page.htm
- http://www.sxxdckj.com/cms/a/Microsoft-Windows-Remote-Desktop-Protocol-yuan-cheng-dai-ma-zhi-xing-lou-dong.html
- https://blog.csdn.net/l714417743/article/details/107469667
- https://www.secrss.com/articles/68984
- https://support.microsoft.com/en-us/topic/customer-guidance-for-cve-2019-0708-remote-desktop-services-remote-code-execution-vulnerability-may-14-2019-0624e35b-5f5d-6da7-632c-27066a79262e
- https://nvd.nist.gov/vuln/detail/cve-2019-0708
- https://portal.msrc.microsoft.com/en-US/security-guidance/advisory/CVE-2019-0708
- https://www.ksyun.com/cms/notice/496.html
- https://learn.microsoft.com/en-us/answers/questions/5844275/windows-remote-desktop-services-(rds)-privilege-es
- https://www.rapid7.com/db/vulnerabilities/msft-cve-2019-0708/
