---
title: Microsoft Active Directory Federation Services 跨站请求伪造漏洞
cve: ''
severity: 中危
type: CSRF
vendor: microsoft
product: Microsoft Active Directory Federation Services
published: '2025-01-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/T-u8iPh3aoeu0YHY3MoiVt1cY9SmNEDj9Uqc2yHSwGnky6mX5gzLW3uTU9-5wbEhQw-NqCVS3bHlI0BSC7w3ikZBu64Fc6rsicVyF-9L0PEAeyk95LhsH3ErN-2sXUASZG0
references:
- https://cve.imfht.com/detail/CVE-2018-8326
- https://www.hkcert.org/tc/security-bulletin/microsoft-windows-active-directory-federation-services-adfs-multiple-vulnerabilities-09-december-2009
- https://avd.aliyun.com/product?prod=active_directory_federation_services
- https://support.microsoft.com/zh-cn/topic/ms13-066-active-directory-%E8%81%94%E5%90%88%E8%BA%AB%E4%BB%BD%E9%AA%8C%E8%AF%81%E6%9C%8D%E5%8A%A1%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E4%BF%A1%E6%81%AF%E6%B3%84%E6%BC%8F-2013-%E5%B9%B4-8-%E6%9C%88-13-%E6%97%A5-370b225d-019d-7511-ae0c-7d4d2baeff3f
- https://nvd.nist.gov/vuln/detail/CVE-2025-21193
- https://support.microsoft.com/en-us/topic/ms15-062-vulnerability-in-active-directory-federation-services-could-allow-elevation-of-privilege-june-9-2015-ddf4faa4-c8bb-e1da-3d63-b3b2b9e4fcf7
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2015/ms15-062
- https://www.cvedetails.com/cve/CVE-2015-1757/
- https://www.rapid7.com/db/vulnerabilities/msft-cve-2018-8547/
---

# Microsoft Active Directory Federation Services 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/T-u8iPh3aoeu0YHY3MoiVt1cY9SmNEDj9Uqc2yHSwGnky6mX5gzLW3uTU9-5wbEhQw-NqCVS3bHlI0BSC7w3ikZBu64Fc6rsicVyF-9L0PEAeyk95LhsH3ErN-2sXUASZG0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：CSRF
- **影响产品**：Microsoft Active Directory Federation Services
- **收录日期**：2025-01-16
- **PoC 状态**：Not yet public

## 描述

Microsoft Active Directory Federation Services是美国微软（Microsoft）公司的一个在Windows Server操作系统上运行的软件组件。它为用户提供对无法通过Active Directory ( AD )使用集成Windows身份验证 (IWA) 的系统和应用程序的单点登录访问。 Microsoft Active Directory Federation Services存在跨站请求伪造漏洞。攻击者利用该漏洞执行欺骗攻击。以下产品和版本受到影响：Windows Server 2019,Windows Server 2019 (Server Core installation),Windows Server 2022,Windows Server 2022 (Server Core installation),Windows Server 2025 (Server Core installation),Windows Server 2022, 23H2 Edition (Server Core installation),Windows Server 2025,Windows Server 2016,Windows Server 2016 (Server Core installation)。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2018-8326
- https://www.hkcert.org/tc/security-bulletin/microsoft-windows-active-directory-federation-services-adfs-multiple-vulnerabilities-09-december-2009
- https://avd.aliyun.com/product?prod=active_directory_federation_services
- https://support.microsoft.com/zh-cn/topic/ms13-066-active-directory-%E8%81%94%E5%90%88%E8%BA%AB%E4%BB%BD%E9%AA%8C%E8%AF%81%E6%9C%8D%E5%8A%A1%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E4%BF%A1%E6%81%AF%E6%B3%84%E6%BC%8F-2013-%E5%B9%B4-8-%E6%9C%88-13-%E6%97%A5-370b225d-019d-7511-ae0c-7d4d2baeff3f
- https://nvd.nist.gov/vuln/detail/CVE-2025-21193
- https://support.microsoft.com/en-us/topic/ms15-062-vulnerability-in-active-directory-federation-services-could-allow-elevation-of-privilege-june-9-2015-ddf4faa4-c8bb-e1da-3d63-b3b2b9e4fcf7
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2015/ms15-062
- https://www.cvedetails.com/cve/CVE-2015-1757/
- https://www.rapid7.com/db/vulnerabilities/msft-cve-2018-8547/
