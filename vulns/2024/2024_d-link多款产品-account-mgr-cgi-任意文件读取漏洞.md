---
title: D-Link多款产品 account_mgr.cgi 任意文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: d-link
product: D-Link
published: '2024-11-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6aFX6K1SzV4xFtBk2yK-oS3BdnIb5qjmf0A8VTzCIecpCt-MGauVJXHzmnnM4LYmENox5ph7UZis2JQhAhBVd3DD6yC_OlTjFvELjWxUkYHeRO3jhu0
references:
- https://nvd.nist.gov/vuln/detail/CVE-2024-10914
- https://github.com/verylazytech/CVE-2024-10914
- https://www.cyfirma.com/research/cve-2024-10914-a-critical-vulnerability-in-d-link-nas-devices/
- https://pentest-tools.com/vulnerabilities-exploits/d-link-nas-command-injection-via-name-parameter_23831
- https://cvefeed.io/vuln/detail/CVE-2024-10914
- https://netsecfish.notion.site/Command-Injection-Vulnerability-in-group-parameter-for-D-Link-NAS-12d6b683e67c803fa1a0c0d236c9a4c5
- https://www.ithome.com.tw/news/166015
- https://fortiguard.fortinet.com/encyclopedia/ips/56857
- https://github.com/K3ysTr0K3R/CVE-2024-10914-EXPLOIT
- https://juejin.cn/post/7618434890031857679
---

# D-Link多款产品 account_mgr.cgi 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6aFX6K1SzV4xFtBk2yK-oS3BdnIb5qjmf0A8VTzCIecpCt-MGauVJXHzmnnM4LYmENox5ph7UZis2JQhAhBVd3DD6yC_OlTjFvELjWxUkYHeRO3jhu0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：D-Link
- **收录日期**：2024-11-08
- **PoC 状态**：Not yet public

## 描述

D-Link DNS-320等都是中国友讯（D-Link）公司的一款NAS（网络附属存储）设备。 D-Link多款产品存在安全漏洞，该漏洞源于对参数name的错误操作会导致操作系统命令注入。以下产品及版本受到影响：D-Link DNS-320、DNS-320LW、DNS-325和DNS-340L 20241028版本及之前版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2024-10914
- https://github.com/verylazytech/CVE-2024-10914
- https://www.cyfirma.com/research/cve-2024-10914-a-critical-vulnerability-in-d-link-nas-devices/
- https://pentest-tools.com/vulnerabilities-exploits/d-link-nas-command-injection-via-name-parameter_23831
- https://cvefeed.io/vuln/detail/CVE-2024-10914
- https://netsecfish.notion.site/Command-Injection-Vulnerability-in-group-parameter-for-D-Link-NAS-12d6b683e67c803fa1a0c0d236c9a4c5
- https://www.ithome.com.tw/news/166015
- https://fortiguard.fortinet.com/encyclopedia/ips/56857
- https://github.com/K3ysTr0K3R/CVE-2024-10914-EXPLOIT
- https://juejin.cn/post/7618434890031857679
