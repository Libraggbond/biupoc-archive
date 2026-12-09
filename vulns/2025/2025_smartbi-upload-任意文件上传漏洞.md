---
title: Smartbi upload 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: smartbi
product: Smartbi
published: '2025-03-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ohBm4rnAd0a_3aXNJoT4LH0D4DdNLzA4LL_3qD50_Rpqiq1pAselqWmHC4Loz3okGiMVPdyAHnFwKqb5Y9i_fGp3
references:
- https://www.secevery.com/toBugInfo?id=1899002370358820866
- https://cve.imfht.com/detail/CVE-2023-7305?lang=en
- https://nvd.nist.gov/vuln/detail/CVE-2023-7305
- https://www.vulncheck.com/advisories/smartbi-rmiservlet-unrestricted-file-upload-rce
- https://access.redhat.com/security/cve/cve-2023-7305
- https://disk.scan.cm/All_wiki/Qingy%E5%AE%89%E5%85%A8%E6%BC%8F%E6%B4%9E%E5%BA%9320210715/Web%E5%AE%89%E5%85%A8/SmartBi/SmartBi%E5%85%A8%E7%89%88%E6%9C%AC%20SQl%E6%B3%A8%E5%85%A5%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/SmartBi%E5%85%A8%E7%89%88%E6%9C%AC%20SQl%E6%B3%A8%E5%85%A5%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md?hash=zE0KEPGJ
- https://www.venustech.com.cn/new_type/aqtg/20191212/18245.html
- https://www.smartbi.com.cn/news_cont/nid/6055.html
- https://y4tacker.github.io/2023/07/05/year/2023/7/%E6%B5%85%E6%9E%90Smartbi%E9%80%BB%E8%BE%91%E6%BC%8F%E6%B4%9E/
- https://www.ch35tnut.com/zh-cn/vulnerability/smartbi-rce/
---

# Smartbi upload 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ohBm4rnAd0a_3aXNJoT4LH0D4DdNLzA4LL_3qD50_Rpqiq1pAselqWmHC4Loz3okGiMVPdyAHnFwKqb5Y9i_fGp3) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：Smartbi
- **收录日期**：2025-03-10
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1899002370358820866
- https://cve.imfht.com/detail/CVE-2023-7305?lang=en
- https://nvd.nist.gov/vuln/detail/CVE-2023-7305
- https://www.vulncheck.com/advisories/smartbi-rmiservlet-unrestricted-file-upload-rce
- https://access.redhat.com/security/cve/cve-2023-7305
- https://disk.scan.cm/All_wiki/Qingy%E5%AE%89%E5%85%A8%E6%BC%8F%E6%B4%9E%E5%BA%9320210715/Web%E5%AE%89%E5%85%A8/SmartBi/SmartBi%E5%85%A8%E7%89%88%E6%9C%AC%20SQl%E6%B3%A8%E5%85%A5%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E/SmartBi%E5%85%A8%E7%89%88%E6%9C%AC%20SQl%E6%B3%A8%E5%85%A5%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md?hash=zE0KEPGJ
- https://www.venustech.com.cn/new_type/aqtg/20191212/18245.html
- https://www.smartbi.com.cn/news_cont/nid/6055.html
- https://y4tacker.github.io/2023/07/05/year/2023/7/%E6%B5%85%E6%9E%90Smartbi%E9%80%BB%E8%BE%91%E6%BC%8F%E6%B4%9E/
- https://www.ch35tnut.com/zh-cn/vulnerability/smartbi-rce/
