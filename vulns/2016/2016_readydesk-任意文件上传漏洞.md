---
title: ReadyDesk 任意文件上传漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: ''
product: ReadyDesk
published: '2016-08-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VPhhzizqftWr_zkEv4xnulWB_HDV0zjATv4Cc0hJVeLopmaoQixrTqDGDe8eCGtznmvnDx7rDeD0LZp0WA
references:
- https://nvd.nist.gov/vuln/detail/CVE-2016-5050
- https://www.cnvd.org.cn/flaw/show/CNVD-2016-06471
- https://www.kb.cert.org/vuls/id/294272
- https://cve.imfht.com/detail/CVE-2016-5050
- https://www.fwqaq.com/news/xtjyyaqbb/675.html
- https://vulnios.com/threats/cve-2016-5050-critical-vulnerability-cve-2016-5050-readydesk-readydesk-2026-05-14
- https://www.threatquarters.com/cves/CVE-2016-5050
- https://www.snort.org/rule_docs/1-42993
- https://hisecure.hinet.net/secureinfo/popup2.php?cert_id=HiNet-2016-0092
---

# ReadyDesk 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VPhhzizqftWr_zkEv4xnulWB_HDV0zjATv4Cc0hJVeLopmaoQixrTqDGDe8eCGtznmvnDx7rDeD0LZp0WA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：ReadyDesk
- **收录日期**：2016-08-27
- **PoC 状态**：Not yet public

## 描述

ReadyDesk是美国ReadyDesk公司的一套基于Web的帮助台软件解决方案。 ReadyDesk 9.1版本中的chat/sendfile.aspx文件存在任意文件上传漏洞。远程攻击者可通过上传和发送‘.aspx’文件请求利用该漏洞执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2016-5050
- https://www.cnvd.org.cn/flaw/show/CNVD-2016-06471
- https://www.kb.cert.org/vuls/id/294272
- https://cve.imfht.com/detail/CVE-2016-5050
- https://www.fwqaq.com/news/xtjyyaqbb/675.html
- https://vulnios.com/threats/cve-2016-5050-critical-vulnerability-cve-2016-5050-readydesk-readydesk-2026-05-14
- https://www.threatquarters.com/cves/CVE-2016-5050
- https://www.snort.org/rule_docs/1-42993
- https://hisecure.hinet.net/secureinfo/popup2.php?cert_id=HiNet-2016-0092
