---
title: Cisco Show and Share 任意文件上传漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: cisco
product: Cisco Show and Share
published: '2011-10-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0wzMnsEmCviLe-LNddiz_oyGfZGNYE31hOgCTVFZKuFM_EyDqOHbXexkm55k_DHgxGL7WaZ7mbILmhz9o5uNWEQjxRgxNQ
references:
- https://www.nsfocus.net/vulndb/17978
- https://www.cisco.com/c/en/us/support/docs/csa/Cisco-SA-20111019-CVE-2011-2585.html
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-20111019-showandshare
---

# Cisco Show and Share 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0wzMnsEmCviLe-LNddiz_oyGfZGNYE31hOgCTVFZKuFM_EyDqOHbXexkm55k_DHgxGL7WaZ7mbILmhz9o5uNWEQjxRgxNQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：Cisco Show and Share
- **收录日期**：2011-10-20
- **PoC 状态**：Not yet public

## 描述

Cisco Show and Share是网络广播和视频共享应用，可创建安全视频通讯、优化全球视频合作、个性化人们之间的连接。 Cisco Show and Share没有正确过滤用户提供的输入，可导致在Web服务器上上传任意文件，可能执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.nsfocus.net/vulndb/17978
- https://www.cisco.com/c/en/us/support/docs/csa/Cisco-SA-20111019-CVE-2011-2585.html
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-20111019-showandshare
