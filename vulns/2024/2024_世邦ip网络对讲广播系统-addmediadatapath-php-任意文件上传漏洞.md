---
title: 世邦IP网络对讲广播系统 addmediadatapath.php 任意文件上传漏洞
cve: ''
severity: 高危
type: 文件上传
vendor: ''
product: 世邦IP网络对讲广播系统
published: '2024-11-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dgsUP06zou35n-h4GkwWjHS09jRTosr2lBDp-JPOiUJSJiUdt5q8fq-L7X-BykeCu91sFokbmPWrwJbbB8m6EY0e2eyDR_XHDNa8wwzT_SJfb8kk1hIFjVf3sWmMCevqL671q-sUlHbI
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%96%E9%82%A6%E9%80%9A%E4%BF%A1/%E4%B8%96%E9%82%A6%E9%80%9A%E4%BF%A1SPON-IP%E7%BD%91%E7%BB%9C%E5%AF%B9%E8%AE%B2%E5%B9%BF%E6%92%AD%E7%B3%BB%E7%BB%9Faddmediadata.php%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E(XVE-2024-19281).md
- https://www.secevery.com/toBugInfo?id=1862102871606870017
- https://zhuanlan.zhihu.com/p/690554365
- https://cn-sec.com/archives/3062886.html
- https://blog.csdn.net/qq_36618918/article/details/135474953
- https://www.secevery.com/toBugInfo?id=1819623707157635074
- https://github.com/bmth666/bmth_notes/blob/main/AI%E5%8D%8A%E8%87%AA%E5%8A%A8%E5%8C%96%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1-%E6%9F%90IP%E7%BD%91%E7%BB%9C%E5%AF%B9%E8%AE%B2%E5%B9%BF%E6%92%AD%E7%B3%BB%E7%BB%9F%EF%BC%88%E5%85%88%E7%9F%A5%E9%A6%96%E5%8F%91%EF%BC%89.md
---

# 世邦IP网络对讲广播系统 addmediadatapath.php 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dgsUP06zou35n-h4GkwWjHS09jRTosr2lBDp-JPOiUJSJiUdt5q8fq-L7X-BykeCu91sFokbmPWrwJbbB8m6EY0e2eyDR_XHDNa8wwzT_SJfb8kk1hIFjVf3sWmMCevqL671q-sUlHbI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件上传
- **影响产品**：世邦IP网络对讲广播系统
- **收录日期**：2024-11-28
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%96%E9%82%A6%E9%80%9A%E4%BF%A1/%E4%B8%96%E9%82%A6%E9%80%9A%E4%BF%A1SPON-IP%E7%BD%91%E7%BB%9C%E5%AF%B9%E8%AE%B2%E5%B9%BF%E6%92%AD%E7%B3%BB%E7%BB%9Faddmediadata.php%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E(XVE-2024-19281).md
- https://www.secevery.com/toBugInfo?id=1862102871606870017
- https://zhuanlan.zhihu.com/p/690554365
- https://cn-sec.com/archives/3062886.html
- https://blog.csdn.net/qq_36618918/article/details/135474953
- https://www.secevery.com/toBugInfo?id=1819623707157635074
- https://github.com/bmth666/bmth_notes/blob/main/AI%E5%8D%8A%E8%87%AA%E5%8A%A8%E5%8C%96%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1-%E6%9F%90IP%E7%BD%91%E7%BB%9C%E5%AF%B9%E8%AE%B2%E5%B9%BF%E6%92%AD%E7%B3%BB%E7%BB%9F%EF%BC%88%E5%85%88%E7%9F%A5%E9%A6%96%E5%8F%91%EF%BC%89.md
