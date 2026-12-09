---
title: Joomla com_rsfiles 组件存在任意文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: joomla
product: Joomla
published: '2023-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MF4FwJRZqBY4bUVj3DECRea6q0phRyedyL6ni0lzsFRgUweYzxAH6y6OR-V3Si23qPC0GstHnYTldrk4Gnb21_eEOuh8h2bidDKtopc_FTt-aw
references:
- https://nvd.nist.gov/vuln/detail/CVE-2007-4504
- https://www.cve.org/CVERecord?id=CVE-2007-4504
- https://www.incibe.es/en/incibe-cert/early-warning/vulnerabilities/cve-2007-4504
- https://www.exploit-db.com/exploits/4307
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2007/CVE-2007-4504.yaml
- https://advisories.checkpoint.com/defense/advisories/public/2014/cpai-2014-2019.html/
- https://exchange.xforce.ibmcloud.com/vulnerabilities/36222
---

# Joomla com_rsfiles 组件存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MF4FwJRZqBY4bUVj3DECRea6q0phRyedyL6ni0lzsFRgUweYzxAH6y6OR-V3Si23qPC0GstHnYTldrk4Gnb21_eEOuh8h2bidDKtopc_FTt-aw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：Joomla
- **收录日期**：2023-03-14
- **PoC 状态**：Not yet public

## 描述

Joomla系统com_rsfiles插件本地文件下载漏洞，攻击者在未授权的情况下，通过get请求即可下载数据库配置文件，造成严重信息泄露，危害网站安全。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2007-4504
- https://www.cve.org/CVERecord?id=CVE-2007-4504
- https://www.incibe.es/en/incibe-cert/early-warning/vulnerabilities/cve-2007-4504
- https://www.exploit-db.com/exploits/4307
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2007/CVE-2007-4504.yaml
- https://advisories.checkpoint.com/defense/advisories/public/2014/cpai-2014-2019.html/
- https://exchange.xforce.ibmcloud.com/vulnerabilities/36222
