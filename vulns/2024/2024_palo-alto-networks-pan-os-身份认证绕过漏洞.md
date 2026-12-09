---
title: Palo Alto Networks PAN-OS 身份认证绕过漏洞
cve: ''
severity: 高危
type: 鉴权绕过
vendor: paloaltonetworks
product: Palo Alto Networks PAN-OS
published: '2024-11-20'
poc: Public
language: http
source: https://github.com/watchtowrlabs/palo-alto-panos-cve-2024-0012
biupoc_url: https://poc.biu.life/ti/TBZEXWJO5eTrPBUQY0sQc44mqGAO71XzYIyhsPNdDt4cC2ed1uC3NbFLN51nVNxAjoLboIWufN3SuZ33sprC3ukfzDU14yW91cPW3EA
references:
- https://security.paloaltonetworks.com/CVE-2025-0108
- https://security.paloaltonetworks.com/CVE-2024-0012
- https://nvd.nist.gov/vuln/detail/CVE-2025-0108
- https://blog.csdn.net/yuanlirong22/article/details/145726928
- https://github.com/iSee857/CVE-2025-0108-PoC
- https://www.secrss.com/articles/72501
- https://www.secrss.com/articles/75569
- https://x.threatbook.com/v5/article?threatInfoID=148127
- https://mvip.tophant.com/detail/1889807933093580800
- https://cloud.tencent.com/developer/article/2549743
- https://thehackernews.com/2025/02/palo-alto-networks-patches.html
- https://slcyber.io/blog/nginx-apache-path-confusion-to-auth-bypass-in-pan-os/
---

# Palo Alto Networks PAN-OS 身份认证绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TBZEXWJO5eTrPBUQY0sQc44mqGAO71XzYIyhsPNdDt4cC2ed1uC3NbFLN51nVNxAjoLboIWufN3SuZ33sprC3ukfzDU14yW91cPW3EA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：鉴权绕过
- **影响产品**：Palo Alto Networks PAN-OS
- **收录日期**：2024-11-20
- **PoC 状态**：Public

## 描述

鉴权绕过漏洞是指攻击者通过某些手段绕过系统的正常权限验证机制，获取未授权的访问或执行权限。这种漏洞通常存在于身份验证、授权检查、权限控制等环节的不足或缺陷中，使得未经授权的用户能够访问或操作敏感数据、执行关键操作，甚至获取系统控制权。

## PoC

```http
https://labs.watchtowr.com/pots-and-pans-aka-an-sslvpn-palo-alto-pan-os-cve-2024-0012-and-cve-2024-9474/

https://github.com/watchtowrlabs/palo-alto-panos-cve-2024-0012
```

独立文件：[`pocs/2024/2024_palo-alto-networks-pan-os-身份认证绕过漏洞.http`](../../pocs/2024/2024_palo-alto-networks-pan-os-身份认证绕过漏洞.http)


## 参考链接

- 来源：https://github.com/watchtowrlabs/palo-alto-panos-cve-2024-0012
- https://security.paloaltonetworks.com/CVE-2025-0108
- https://security.paloaltonetworks.com/CVE-2024-0012
- https://nvd.nist.gov/vuln/detail/CVE-2025-0108
- https://blog.csdn.net/yuanlirong22/article/details/145726928
- https://github.com/iSee857/CVE-2025-0108-PoC
- https://www.secrss.com/articles/72501
- https://www.secrss.com/articles/75569
- https://x.threatbook.com/v5/article?threatInfoID=148127
- https://mvip.tophant.com/detail/1889807933093580800
- https://cloud.tencent.com/developer/article/2549743
- https://thehackernews.com/2025/02/palo-alto-networks-patches.html
- https://slcyber.io/blog/nginx-apache-path-confusion-to-auth-bypass-in-pan-os/
