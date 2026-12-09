---
title: libbpg 远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: libbpg
published: '2016-07-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YPCueyt4_kkJ6g7yiFIdI7rd8QuU5orrkid0SZebMAVjPp9n-zgNlrPMxwenYY0sEwJjqOJbV8DsvQ
references:
- https://nvd.nist.gov/vuln/detail/CVE-2016-8710
- https://blog.talosintelligence.com/vulnerability-spotlight-libbpg-image/
- https://blogs.cisco.com/security/talos/bbpg-image-decoding-code-execution
- https://www.kb.cert.org/vuls/id/123799
- https://dbugs.ptsecurity.com/vulnerability/PT-2017-9753
- https://cve.imfht.com/product/libbpg?lang=en
- https://github.com/leonzhao7/vulnerability/blob/master/A%20heap-buffer-overflow%20vulnerability%20in%20hevc_decode_init1%20of%20libbpg.md
---

# libbpg 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YPCueyt4_kkJ6g7yiFIdI7rd8QuU5orrkid0SZebMAVjPp9n-zgNlrPMxwenYY0sEwJjqOJbV8DsvQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：libbpg
- **收录日期**：2016-07-16
- **PoC 状态**：Not yet public

## 描述

libbpg是一种新型的图片格式库。 libbpg 0.9.5至0.9.7版本中存在远程代码执行漏洞。攻击者可利用该漏洞在用户运行的受影响应用程序上下文中执行任意代码。也可能造成拒绝服务。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2016-8710
- https://blog.talosintelligence.com/vulnerability-spotlight-libbpg-image/
- https://blogs.cisco.com/security/talos/bbpg-image-decoding-code-execution
- https://www.kb.cert.org/vuls/id/123799
- https://dbugs.ptsecurity.com/vulnerability/PT-2017-9753
- https://cve.imfht.com/product/libbpg?lang=en
- https://github.com/leonzhao7/vulnerability/blob/master/A%20heap-buffer-overflow%20vulnerability%20in%20hevc_decode_init1%20of%20libbpg.md
