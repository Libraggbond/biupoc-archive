---
title: Microsoft Office 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: microsoft
product: Microsoft Office
published: '2024-02-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/o6p78W64-ciJoS2jXsUddB_QglBdiUlgc94vAc4f-IOF07GmwcZuy91-ItK86m6nlTCnYjJvlDkVBezK_ATpMji_PzQ
references:
- https://support.microsoft.com/zh-cn/topic/ms15-059-microsoft-office-%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-2015-%E5%B9%B4-6-%E6%9C%88-9-%E6%97%A5-58b669b6-f822-c50d-0183-2e7c4ec1c2d6
- https://www.cnblogs.com/Hi-blog/p/7878054.html
- https://www.cup.edu.cn/nic/docs/2025-05/0e12684931824cbca21264ea9f9e2cf2.pdf
- https://www.h3c.com/cn/d_201710/1039513_30003_0.htm
- https://zhuanlan.zhihu.com/p/45490411
- https://support.microsoft.com/zh-cn/topic/ms10-087-microsoft-office-%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-8b6de553-32fc-c6b8-c2b9-cae72fb6703e
- https://rivers.chaitin.cn/blog/cq951790lnechd244h7g
- https://nic.xust.edu.cn/info/1053/2175.htm
- https://x7peeps.com/%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/CVE-2017-11882-Office%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/index.html
- https://blog.csdn.net/zzgslh/article/details/105399607
- https://www.anquanke.com/post/id/308412
- https://itec.tsyzh.edu.cn/info/1005/1097.htm
- https://www.leadsec.com.cn/News_detail/24.html
- https://www.tenablecloud.cn/plugins/nessus/85350
- https://blog.nsfocus.net/microsoft-word-cve-2023-21716/
- https://cloud.tencent.com/developer/article/2569807
- https://nic.nefu.edu.cn/info/1019/1703.htm
- https://support.microsoft.com/en-us/topic/ms10-087-vulnerabilities-in-microsoft-office-could-allow-remote-code-execution-8b6de553-32fc-c6b8-c2b9-cae72fb6703e
- https://unit42.paloaltonetworks.com/cve-2023-36884-rce/
---

# Microsoft Office 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/o6p78W64-ciJoS2jXsUddB_QglBdiUlgc94vAc4f-IOF07GmwcZuy91-ItK86m6nlTCnYjJvlDkVBezK_ATpMji_PzQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Microsoft Office
- **收录日期**：2024-02-13
- **PoC 状态**：Not yet public

## 描述

Microsoft Office是美国微软（Microsoft）公司的一款办公软件套件产品。该产品常用组件包括Word、Excel、Access、Powerpoint、FrontPage等。 Microsoft Office存在安全漏洞。以下产品和版本受到影响：Microsoft Publisher 2016 (32-bit edition),Microsoft Publisher 2016 (64-bit edition),Skype for Business 2016 (32-bit),Skype for Business 2016 (64-bit),Microsoft Office 2019 for 32-bit editions,Microsoft Office 2019 for 64-bit editions,Microsoft Office LTSC 2021 for 64-bit editions,Microsoft Office LTSC 2021 for 32-bit editions,Microsoft Excel 2016 (32-bit edition),Microsoft Excel 2016 (64-bit edition),Microsoft Office 2016 (32-bit edition),Microsoft Office 2016 (64-bit edition),Microsoft PowerPoint 2016 (32-bit edition),Microsoft PowerPoint 2016 (64-bit edition),Microsoft Visio 2016 (32-bit edition),Microsoft Visio 2016 (64-bit edition),Microsoft Word 2016 (32-bit edition),Microsoft Word 2016 (64-bit edition)。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://support.microsoft.com/zh-cn/topic/ms15-059-microsoft-office-%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-2015-%E5%B9%B4-6-%E6%9C%88-9-%E6%97%A5-58b669b6-f822-c50d-0183-2e7c4ec1c2d6
- https://www.cnblogs.com/Hi-blog/p/7878054.html
- https://www.cup.edu.cn/nic/docs/2025-05/0e12684931824cbca21264ea9f9e2cf2.pdf
- https://www.h3c.com/cn/d_201710/1039513_30003_0.htm
- https://zhuanlan.zhihu.com/p/45490411
- https://support.microsoft.com/zh-cn/topic/ms10-087-microsoft-office-%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-8b6de553-32fc-c6b8-c2b9-cae72fb6703e
- https://rivers.chaitin.cn/blog/cq951790lnechd244h7g
- https://nic.xust.edu.cn/info/1053/2175.htm
- https://x7peeps.com/%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/CVE-2017-11882-Office%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/index.html
- https://blog.csdn.net/zzgslh/article/details/105399607
- https://www.anquanke.com/post/id/308412
- https://itec.tsyzh.edu.cn/info/1005/1097.htm
- https://www.leadsec.com.cn/News_detail/24.html
- https://www.tenablecloud.cn/plugins/nessus/85350
- https://blog.nsfocus.net/microsoft-word-cve-2023-21716/
- https://cloud.tencent.com/developer/article/2569807
- https://nic.nefu.edu.cn/info/1019/1703.htm
- https://support.microsoft.com/en-us/topic/ms10-087-vulnerabilities-in-microsoft-office-could-allow-remote-code-execution-8b6de553-32fc-c6b8-c2b9-cae72fb6703e
- https://unit42.paloaltonetworks.com/cve-2023-36884-rce/
