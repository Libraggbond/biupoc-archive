---
title: SawtoothSoftware Lighthouse Studio 存在远程代码执行漏洞
cve: ''
severity: 严重
type: 代码注入
vendor: ''
product: SawtoothSoftware Lighthouse Studio
published: '2025-07-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Zsz0Ro8FwXNTeOFr5DFzrP8dGHK4pr4HZmlpoxzerFC12XJnEq06CgRCmVLllGQSLO8aGB8UB341_08AnKj0T92b-ctgVpdJoQ9BIXtedByQTNd5-1tqYWtRUK8
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-34300
- https://slcyber.io/assetnote-security-research-center/rce-in-the-most-popular-survey-software-youve-never-heard-of/
- https://www.vulncheck.com/advisories/sawtooth-software-lighthouse-studio-preauthentication-rce
- https://sawtoothsoftware.com/resources/software-downloads/lighthouse-studio/version-history
- https://www.rapid7.com/db/modules/exploit/multi/http/lighthouse_studio_unauth_rce_cve_2025_34300/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2025/CVE-2025-34300.yaml
- https://slcyber.io/press/searchlight-cyber-uncovers-high-severity-remote-code-execution-vulnerability-in-popular-survey-software/
- https://cybersecuritynews.com/lighthouse-studio-rce-vulnerability/
- https://gbhackers.com/attackers-can-exploit-lighthouse-studio-rce-bug/
- https://securityonline.info/cve-2025-34300-cvss-10-critical-rce-flaw-in-lighthouse-studios-cgi-scripts-threatens-survey-servers-worldwide/
---

# SawtoothSoftware Lighthouse Studio 存在远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Zsz0Ro8FwXNTeOFr5DFzrP8dGHK4pr4HZmlpoxzerFC12XJnEq06CgRCmVLllGQSLO8aGB8UB341_08AnKj0T92b-ctgVpdJoQ9BIXtedByQTNd5-1tqYWtRUK8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码注入
- **影响产品**：SawtoothSoftware Lighthouse Studio
- **收录日期**：2025-07-17
- **PoC 状态**：Not yet public

## 描述

Sawtooth Software 9.16.14之前的Lighthouse Studio版本中存在预身份验证远程代码执行漏洞。该问题源于PerlCGI组件“ciwweb.pl”中“eval”函数的不安全使用，其中攻击者在“hid_Random_ACARAT”中提供的输入直接传递给“eval“。这使得远程未经身份验证的攻击者能够在服务器上执行任意Perl代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-34300
- https://slcyber.io/assetnote-security-research-center/rce-in-the-most-popular-survey-software-youve-never-heard-of/
- https://www.vulncheck.com/advisories/sawtooth-software-lighthouse-studio-preauthentication-rce
- https://sawtoothsoftware.com/resources/software-downloads/lighthouse-studio/version-history
- https://www.rapid7.com/db/modules/exploit/multi/http/lighthouse_studio_unauth_rce_cve_2025_34300/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2025/CVE-2025-34300.yaml
- https://slcyber.io/press/searchlight-cyber-uncovers-high-severity-remote-code-execution-vulnerability-in-popular-survey-software/
- https://cybersecuritynews.com/lighthouse-studio-rce-vulnerability/
- https://gbhackers.com/attackers-can-exploit-lighthouse-studio-rce-bug/
- https://securityonline.info/cve-2025-34300-cvss-10-critical-rce-flaw-in-lighthouse-studios-cgi-scripts-threatens-survey-servers-worldwide/
