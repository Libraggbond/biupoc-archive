---
title: Microsoft Word 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: microsoft
product: Microsoft Word
published: '2010-10-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/whVvn6Y5-DAHeJWkxYRJltehZgY54Fhc8ChrmExCVDTRInqOG67Dc8Wfsj9FuzFbZBRAq9jAKyFR-JvmVUVgvzck
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/others/Microsoft-Word-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2023-21716.md
- https://e.bua.edu.cn/info/1062/1437.htm
- https://www.h3c.com/cn/d_202304/1830809_30003_0.htm
- http://nic.hitsz.edu.cn/info/1083/1177.htm
- https://www.picussecurity.com/resource/blog/cve-2023-21716-microsoft-word-remote-code-execution-exploit-explained
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2023-21716
- https://www.netskope.com/blog/cve-2023-21716-microsoft-word-rce-vulnerability
- https://support.microsoft.com/zh-cn/topic/microsoft-%E5%AE%89%E5%85%A8%E5%85%AC%E5%91%8A-microsoft-word-%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-d465fd6c-f7e5-f347-8deb-e554bbdd62c9
- https://xxzx.jxqy.edu.cn/info/1077/1080.htm
- https://www.aqtd.com/nd.jsp?id=3513
---

# Microsoft Word 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/whVvn6Y5-DAHeJWkxYRJltehZgY54Fhc8ChrmExCVDTRInqOG67Dc8Wfsj9FuzFbZBRAq9jAKyFR-JvmVUVgvzck) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Microsoft Word
- **收录日期**：2010-10-14
- **PoC 状态**：Not yet public

## 描述

Microsoft Word 2002 SP3和Office 2004都是微软发布的非常流行的办公软件。 Microsoft Word 在分析特制 Word 文件时处理未初始化的指针的方式中存在一个远程执行代码漏洞。 成功利用此漏洞的攻击者可以完全控制受影响的系统。 攻击者可随后安装程序；查看、更改或删除数据；或者创建拥有完全用户权限的新帐户。 那些帐户被配置为拥有较少系统用户权限的用户比具有管理用户权限的用户受到的影响要小。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/others/Microsoft-Word-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2023-21716.md
- https://e.bua.edu.cn/info/1062/1437.htm
- https://www.h3c.com/cn/d_202304/1830809_30003_0.htm
- http://nic.hitsz.edu.cn/info/1083/1177.htm
- https://www.picussecurity.com/resource/blog/cve-2023-21716-microsoft-word-remote-code-execution-exploit-explained
- https://msrc.microsoft.com/update-guide/vulnerability/CVE-2023-21716
- https://www.netskope.com/blog/cve-2023-21716-microsoft-word-rce-vulnerability
- https://support.microsoft.com/zh-cn/topic/microsoft-%E5%AE%89%E5%85%A8%E5%85%AC%E5%91%8A-microsoft-word-%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-d465fd6c-f7e5-f347-8deb-e554bbdd62c9
- https://xxzx.jxqy.edu.cn/info/1077/1080.htm
- https://www.aqtd.com/nd.jsp?id=3513
