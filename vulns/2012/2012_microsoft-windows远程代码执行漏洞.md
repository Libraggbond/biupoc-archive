---
title: Microsoft Windows远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: microsoft
product: Windows
published: '2012-04-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/93aMaoYm4ZTYP2olenPutWytLOhjmWKOr_au0n2k2UuVlLQzqnJ0_IGAdrs4zZO8xoJ3MADPdaRFlBHUfYYOQl4V6hc
references:
- https://zhuanlan.zhihu.com/p/714287242
- https://nic.bfa.edu.cn/info/1003/1465.htm
- https://www.bit.edu.cn/tzgg17/wlfw/331b19bd83ec4573bc9a8eea821a3713.htm
- https://www.cnblogs.com/yuzly/p/11485316.html
- https://www.ksyun.com/cms/notice/496.html
- http://nic.hitsz.edu.cn/info/1083/1381.htm
- https://help.aliyun.com/zh/ecs/vulnerability-announcement-or-windows-tcp-or-ip-remote-code-execution-vulnerability
- https://www.cert.org.cn/publish/main/9/2019/20190515134947228198452/20190515134947228198452_.html
- https://tech.powereasy.net/cpzsk/wzfwqwlaq/content_24829
- https://inc.xmu.edu.cn/inc2024/info/1031/6731.htm
- https://net.xju.edu.cn/info/1158/1679.htm
- https://www.secrss.com/articles/69195
- https://www.amuyun.cn/helpcontent/64.html
- https://www.nc.sdu.edu.cn/info/1007/2091.htm
- https://www.blumira.com/blog/cve-2024-38063-windows-tcp/ip-remote-code-execution-vulnerability
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2024-38063
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2024-38077
---

# Microsoft Windows远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/93aMaoYm4ZTYP2olenPutWytLOhjmWKOr_au0n2k2UuVlLQzqnJ0_IGAdrs4zZO8xoJ3MADPdaRFlBHUfYYOQl4V6hc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Windows
- **收录日期**：2012-04-11
- **PoC 状态**：Not yet public

## 描述

Microsoft Windows是美国微软（Microsoft）公司发布的一系列操作系统。 Microsoft Windows XP SP2和SP3版本、Windows Server 2003 SP2版本、Windows Vista SP2版本、Windows Server 2008 SP2版本、R2版本、R2 SP1版本，Windows 7 Gold版本和SP1版本和Windows 8 Consumer Preview版本中的Authenticode Signature Verification函数中存在漏洞，该漏洞源于没有正确验证签名的便携式可执行（PE）文件的摘要。远程攻击者可利用该漏洞借助有附加内容的修改过的文件，执行任意代码。也称“WinVerifyTrust Signature Validation漏洞”。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zhuanlan.zhihu.com/p/714287242
- https://nic.bfa.edu.cn/info/1003/1465.htm
- https://www.bit.edu.cn/tzgg17/wlfw/331b19bd83ec4573bc9a8eea821a3713.htm
- https://www.cnblogs.com/yuzly/p/11485316.html
- https://www.ksyun.com/cms/notice/496.html
- http://nic.hitsz.edu.cn/info/1083/1381.htm
- https://help.aliyun.com/zh/ecs/vulnerability-announcement-or-windows-tcp-or-ip-remote-code-execution-vulnerability
- https://www.cert.org.cn/publish/main/9/2019/20190515134947228198452/20190515134947228198452_.html
- https://tech.powereasy.net/cpzsk/wzfwqwlaq/content_24829
- https://inc.xmu.edu.cn/inc2024/info/1031/6731.htm
- https://net.xju.edu.cn/info/1158/1679.htm
- https://www.secrss.com/articles/69195
- https://www.amuyun.cn/helpcontent/64.html
- https://www.nc.sdu.edu.cn/info/1007/2091.htm
- https://www.blumira.com/blog/cve-2024-38063-windows-tcp/ip-remote-code-execution-vulnerability
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2024-38063
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2024-38077
