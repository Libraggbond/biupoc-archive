---
title: TOTOLINK cstecgi.cgi 命令注入漏洞
cve: ''
severity: 高危
type: Injection
vendor: totolink
product: TOTOLINK cstecgi.cgi
published: '2024-06-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-YpCppuEDIeEwSc7iaPqq_Mt0-rfAz8E8YVpiyFNk8UqeoYh86HLhLKKdTl-fkhayw54LfqGPT1F0uvPvMli
references:
- https://github.com/zxsssd/TotoLink-
- https://www.ithome.com.tw/news/168560
- https://www.iotsec-zone.com/article/317
- https://nvd.nist.gov/vuln/detail/CVE-2026-7240
- https://avd.aliyun.com/detail?id=AVD-2024-10966
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-44851
- https://www.anquanke.com/post/id/282739
- https://cve.imfht.com/detail/CVE-2025-1340
- https://app.opencve.io/cve/?vendor=totolink
- https://www.cnvd.org.cn/flaw/show/CNVD-2026-00121
- https://cve.imfht.com/intel/590767
- https://www.vulncheck.com/advisories/totolink-routers-authenticated-command-injection-via-cstecgi-cgi
- https://www.cnvd.org.cn/flaw/show/CNVD-2026-18804
- https://www.cnvd.org.cn/flaw/show/CNVD-2026-00123
- https://www.cnvd.org.cn/flaw/show/CNVD-2026-16680
- https://github.com/Objia/Vulnerability_analysis_reproduction/blob/master/TOTOLINK%20N200RE%E7%99%BB%E5%BD%95%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9E%E5%92%8C%E5%91%BD%E4%BB%A4%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90.md
- https://github.com/emadshanab/goby-poc/blob/main/TotoLink-FileName-RCE(CVE-2022-26210).json
---

# TOTOLINK cstecgi.cgi 命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-YpCppuEDIeEwSc7iaPqq_Mt0-rfAz8E8YVpiyFNk8UqeoYh86HLhLKKdTl-fkhayw54LfqGPT1F0uvPvMli) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Injection
- **影响产品**：TOTOLINK cstecgi.cgi
- **收录日期**：2024-06-28
- **PoC 状态**：Not yet public

## 描述

TOTOLINK中存在命令注入漏洞，该漏洞是由于cstecgi.cgi对用户数据缺乏验证导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/zxsssd/TotoLink-
- https://www.ithome.com.tw/news/168560
- https://www.iotsec-zone.com/article/317
- https://nvd.nist.gov/vuln/detail/CVE-2026-7240
- https://avd.aliyun.com/detail?id=AVD-2024-10966
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-44851
- https://www.anquanke.com/post/id/282739
- https://cve.imfht.com/detail/CVE-2025-1340
- https://app.opencve.io/cve/?vendor=totolink
- https://www.cnvd.org.cn/flaw/show/CNVD-2026-00121
- https://cve.imfht.com/intel/590767
- https://www.vulncheck.com/advisories/totolink-routers-authenticated-command-injection-via-cstecgi-cgi
- https://www.cnvd.org.cn/flaw/show/CNVD-2026-18804
- https://www.cnvd.org.cn/flaw/show/CNVD-2026-00123
- https://www.cnvd.org.cn/flaw/show/CNVD-2026-16680
- https://github.com/Objia/Vulnerability_analysis_reproduction/blob/master/TOTOLINK%20N200RE%E7%99%BB%E5%BD%95%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9E%E5%92%8C%E5%91%BD%E4%BB%A4%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90.md
- https://github.com/emadshanab/goby-poc/blob/main/TotoLink-FileName-RCE(CVE-2022-26210).json
