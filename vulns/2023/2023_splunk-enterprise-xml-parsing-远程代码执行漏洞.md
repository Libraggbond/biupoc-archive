---
title: Splunk Enterprise XML Parsing 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: splunk
product: Splunk
published: '2023-11-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/c2JGH9C90hxuvqG8Dmuwmpry002C0xm547FHy_QGqnv-8Xdza3x32YqkpT_daKR78FjryUZlR9MIF38tgKgbEbNf7H1sacI-TDgmVZMncNaI
references:
- https://advisory.splunk.com/advisories/SVD-2023-1104
- https://www.lmboke.com/archives/splunk-enterprise-xml-parsing-yuan-cheng-dai-ma-zhi-xing-lou-dong-cve-2023-46214
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/Splunk%20Enterprise/Splunk-Enterprise%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E(CVE-2023-46214).md
- https://nic.seu.edu.cn/info/1047/1284.htm
- https://stack.chaitin.com/vuldb/detail/40208384-9d58-46ef-a978-4d663ea7df08
- https://avd.aliyun.com/detail?id=AVD-2023-46214
- https://qkl.seebug.org/vuldb/ssvid-99784
- https://www.rapid7.com/db/vulnerabilities/splunk-cve-2023-46214/
- https://www.cve.org/CVERecord?id=CVE-2023-46214
- https://blog.hrncirik.net/cve-2023-46214-analysis
- https://www.sonicwall.com/blog/splunk-remote-code-execution-cve-2023-46214
---

# Splunk Enterprise XML Parsing 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/c2JGH9C90hxuvqG8Dmuwmpry002C0xm547FHy_QGqnv-8Xdza3x32YqkpT_daKR78FjryUZlR9MIF38tgKgbEbNf7H1sacI-TDgmVZMncNaI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Splunk
- **收录日期**：2023-11-18
- **PoC 状态**：Not yet public

## 描述

在 Splunk Enterprise 9.0.7 及 9.1.2 版本之前，Splunk Enterprise 未能对用户提供的可扩展样式表语言转换（XSLT）进行安全的清理。这意味着攻击者可以上传恶意的 XSLT，从而导致在 Splunk Enterprise 实例上远程执行代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://advisory.splunk.com/advisories/SVD-2023-1104
- https://www.lmboke.com/archives/splunk-enterprise-xml-parsing-yuan-cheng-dai-ma-zhi-xing-lou-dong-cve-2023-46214
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/Splunk%20Enterprise/Splunk-Enterprise%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E(CVE-2023-46214).md
- https://nic.seu.edu.cn/info/1047/1284.htm
- https://stack.chaitin.com/vuldb/detail/40208384-9d58-46ef-a978-4d663ea7df08
- https://avd.aliyun.com/detail?id=AVD-2023-46214
- https://qkl.seebug.org/vuldb/ssvid-99784
- https://www.rapid7.com/db/vulnerabilities/splunk-cve-2023-46214/
- https://www.cve.org/CVERecord?id=CVE-2023-46214
- https://blog.hrncirik.net/cve-2023-46214-analysis
- https://www.sonicwall.com/blog/splunk-remote-code-execution-cve-2023-46214
