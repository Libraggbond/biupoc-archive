---
title: 华夏ERP plugin 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: ''
product: Gin
published: '2024-12-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0P9UvakTPIIzzHDArka8LNu8Igd7fhUzDtXCCj4KSvsuRIsqU966wnud7IGthKke8mVvHrPejBMJmNW5tusX-C2yyp8
references:
- https://rivers.chaitin.cn/blog/cr6te1h0lne84lm7489g
- https://cn-sec.com/archives/3100792.html
- https://www.ihonker.com/thread-32476-1-1.html
- https://www.cnblogs.com/lun-netsafe/p/18855926
- https://xilitter.github.io/2024/04/30/java%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1-%E5%8D%8E%E5%A4%8FERP-v2-3/index.html
- https://cn-sec.com/archives/387212.html
- https://drun1baby.top/2022/09/30/Java-%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1%E4%B9%8B%E5%8D%8E%E5%A4%8F-ERP-CMS-V2.3/
- https://github.com/zan8in/wy876-POC
---

# 华夏ERP plugin 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0P9UvakTPIIzzHDArka8LNu8Igd7fhUzDtXCCj4KSvsuRIsqU966wnud7IGthKke8mVvHrPejBMJmNW5tusX-C2yyp8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Gin
- **收录日期**：2024-12-31
- **PoC 状态**：Not yet public

## 描述

远程代码执行漏洞是指攻击者通过某些漏洞在服务器上执行任意代码，这通常是由于应用程序对外部输入的验证不足或处理不当造成的。攻击者可以利用这个漏洞上传恶意代码或直接通过HTTP请求发送恶意代码，从而控制服务器，进行包括数据窃取、网站篡改、服务器资源滥用等在内的多种恶意行为。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://rivers.chaitin.cn/blog/cr6te1h0lne84lm7489g
- https://cn-sec.com/archives/3100792.html
- https://www.ihonker.com/thread-32476-1-1.html
- https://www.cnblogs.com/lun-netsafe/p/18855926
- https://xilitter.github.io/2024/04/30/java%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1-%E5%8D%8E%E5%A4%8FERP-v2-3/index.html
- https://cn-sec.com/archives/387212.html
- https://drun1baby.top/2022/09/30/Java-%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1%E4%B9%8B%E5%8D%8E%E5%A4%8F-ERP-CMS-V2.3/
- https://github.com/zan8in/wy876-POC
