---
title: 用友NC OAUserQryServlet 反序列化漏洞
cve: ''
severity: 高危
type: 不安全的反序列化
vendor: 用友
product: 用友NC
published: '2025-10-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/GiAfPEl3RcEeX6nlmII01ZdjP1I1bPnMC3r_SBHk1mQ71snVMC8FTIWECBVxFmvm2ryr59CX4kvlrmGlz1i-j53xonl0p5A
references:
- https://mrxn.net/jswz/yonyou-OAUserQryServlet-rce-sqli.html
- https://github.com/bmth666/Yongyou-Unserialize-plus
- https://disk.scan.cm/All_wiki/%E4%BD%A9%E5%A5%87PeiQi-WIKI-POC-2021-7-20%E6%BC%8F%E6%B4%9E%E5%BA%93/PeiQi_Wiki/OA%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20NC%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96RCE%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_39573664/article/details/135362806
- https://zgao.top/%E7%94%A8%E5%8F%8B%E5%A4%9A%E4%B8%AA%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0%E5%90%88%E9%9B%86/
- https://nosec.org/m/share/4472.html
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/%E7%94%A8%E5%8F%8Bnc/%E7%94%A8%E5%8F%8Bnc%206.5%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E/
- https://blog.nsfocus.net/nc/
- https://cn-sec.com/archives/4597945.html
---

# 用友NC OAUserQryServlet 反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GiAfPEl3RcEeX6nlmII01ZdjP1I1bPnMC3r_SBHk1mQ71snVMC8FTIWECBVxFmvm2ryr59CX4kvlrmGlz1i-j53xonl0p5A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：不安全的反序列化
- **影响产品**：用友NC
- **收录日期**：2025-10-22
- **PoC 状态**：Not yet public

## 描述

用友NC OAUserQryServlet 反序列化漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/yonyou-OAUserQryServlet-rce-sqli.html
- https://github.com/bmth666/Yongyou-Unserialize-plus
- https://disk.scan.cm/All_wiki/%E4%BD%A9%E5%A5%87PeiQi-WIKI-POC-2021-7-20%E6%BC%8F%E6%B4%9E%E5%BA%93/PeiQi_Wiki/OA%E4%BA%A7%E5%93%81%E6%BC%8F%E6%B4%9E/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%20NC%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96RCE%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_39573664/article/details/135362806
- https://zgao.top/%E7%94%A8%E5%8F%8B%E5%A4%9A%E4%B8%AA%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0%E5%90%88%E9%9B%86/
- https://nosec.org/m/share/4472.html
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/%E7%94%A8%E5%8F%8Bnc/%E7%94%A8%E5%8F%8Bnc%206.5%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E/
- https://blog.nsfocus.net/nc/
- https://cn-sec.com/archives/4597945.html
