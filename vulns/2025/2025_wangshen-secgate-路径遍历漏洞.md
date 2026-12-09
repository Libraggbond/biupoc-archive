---
title: Wangshen SecGate 路径遍历漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: ''
product: Wangshen SecGate
published: '2025-05-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RrIHBighUUbecfIM0eko3ThXfxevY0wpnFpHIzMoNfADSDUyPNFZuygfMt9UVl9kOuFL8B3MvziZluQX
references:
- https://nvd.nist.gov/vuln/detail/cve-2025-4078
- https://pentest-tools.com/vulnerabilities-exploits/wangshen-secgate-3600-path-traversal-vulnerability_28853
- https://www.tenable.com/cve/CVE-2025-4078
- https://nvd.nist.gov/vuln/detail/cve-2025-4186
- https://www.cvedetails.com/cve/CVE-2025-4185/
- https://cve.imfht.com/detail/CVE-2025-4185?lang=en
- https://cert.kenet.or.ke/cve-2025-4078-wangshen-secgate-3600-2400-file-path-traversal-vulnerability
- https://s4e.io/tools/wangshen-secgate-path-traversal-vulnerability-cve-2025-4078
- https://access.redhat.com/security/cve/cve-2025-4185
---

# Wangshen SecGate 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RrIHBighUUbecfIM0eko3ThXfxevY0wpnFpHIzMoNfADSDUyPNFZuygfMt9UVl9kOuFL8B3MvziZluQX) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：Wangshen SecGate
- **收录日期**：2025-05-02
- **PoC 状态**：Not yet public

## 描述

Wangshen SecGate是中国网神（Wangshen）公司的一系列千兆防火墙。 Wangshen SecGate 3600存在路径遍历漏洞，该漏洞源于文件?g=log_export_file中参数file_name处理不当，可能导致路径遍历攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/cve-2025-4078
- https://pentest-tools.com/vulnerabilities-exploits/wangshen-secgate-3600-path-traversal-vulnerability_28853
- https://www.tenable.com/cve/CVE-2025-4078
- https://nvd.nist.gov/vuln/detail/cve-2025-4186
- https://www.cvedetails.com/cve/CVE-2025-4185/
- https://cve.imfht.com/detail/CVE-2025-4185?lang=en
- https://cert.kenet.or.ke/cve-2025-4078-wangshen-secgate-3600-2400-file-path-traversal-vulnerability
- https://s4e.io/tools/wangshen-secgate-path-traversal-vulnerability-cve-2025-4078
- https://access.redhat.com/security/cve/cve-2025-4185
