---
title: kkFileView /getCorsFile 服务器端请求伪造漏洞
cve: ''
severity: 高危
type: 服务器端请求伪造
vendor: keking
product: kkFileView
published: '2026-01-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SOqYr59HAskkpEO2knTgPOxZ1YhTQ8A1J_MJjfi-nFJh1FrjbruBu-rPcPr7xLKFzroO4Lg7LnKNL7Qb8az-lqdqPWKy4WBPnvULc-OnuA
references:
- https://github.com/kekingcn/kkFileView/issues/392
- https://nvd.nist.gov/vuln/detail/CVE-2022-43140
- https://avd.aliyun.com/detail?id=AVD-2022-43140
- https://dbugs.ptsecurity.com/vulnerability/PT-2022-26771
- https://github.com/advisories/GHSA-hxhg-m762-rjxh
- https://s4e.io/tools/kkfileview-ssrf-cve-2022-43140
- https://pentest-tools.com/vulnerabilities-exploits/kkfileview-410-server-side-request-forgery_2115
- https://blog.csdn.net/weixin_39997829/article/details/136812989
- https://www.cnblogs.com/backlion/p/17372724.html
- https://github.com/emadshanab/goby-poc/blob/main/kkFileView-SSRF-vulnerability.json
---

# kkFileView /getCorsFile 服务器端请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SOqYr59HAskkpEO2knTgPOxZ1YhTQ8A1J_MJjfi-nFJh1FrjbruBu-rPcPr7xLKFzroO4Lg7LnKNL7Qb8az-lqdqPWKy4WBPnvULc-OnuA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：服务器端请求伪造
- **影响产品**：kkFileView
- **收录日期**：2026-01-23
- **PoC 状态**：Not yet public

## 描述

系统/getCorsFile接口存在服务器端请求伪造（SSRF）漏洞，该接口接收urlPath参数但未对请求的目标地址进行有效过滤和限制。攻击者可构造包含内网地址或特殊协议的urlPath参数发送至该接口，触发SSRF漏洞，可导致服务器发起指定的网络请求（如DNS查询、内网探测），若服务器配置不当，还可能读取内网资源、执行端口扫描等，造成敏感信息泄露、内网渗透等严重风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/kekingcn/kkFileView/issues/392
- https://nvd.nist.gov/vuln/detail/CVE-2022-43140
- https://avd.aliyun.com/detail?id=AVD-2022-43140
- https://dbugs.ptsecurity.com/vulnerability/PT-2022-26771
- https://github.com/advisories/GHSA-hxhg-m762-rjxh
- https://s4e.io/tools/kkfileview-ssrf-cve-2022-43140
- https://pentest-tools.com/vulnerabilities-exploits/kkfileview-410-server-side-request-forgery_2115
- https://blog.csdn.net/weixin_39997829/article/details/136812989
- https://www.cnblogs.com/backlion/p/17372724.html
- https://github.com/emadshanab/goby-poc/blob/main/kkFileView-SSRF-vulnerability.json
