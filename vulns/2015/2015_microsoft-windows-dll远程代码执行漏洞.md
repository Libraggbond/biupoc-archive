---
title: Microsoft Windows DLL远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: microsoft
product: Windows
published: '2015-07-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/aNt315qvX_pLhsoQVJ25rybUOUIOS6iQ9uE-DhwEM2HDW_r_rclpVKP0-7v61_w9iNrNMeH1y5noPTRnopq89aChzIMKvji4
references:
- https://support.microsoft.com/zh-cn/topic/windows-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-2017-%E5%B9%B4-6-%E6%9C%88-13-%E6%97%A5-246e1905-e687-3e7e-24e3-ca51c2cce0a1
- https://www.cnblogs.com/mrhonest/p/10892974.html
- https://zone.ci/aliyun/ali_nvd/186298.html
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2015/ms15-069
- https://www.rapid7.com/db/vulnerabilities/msft-cve-2017-0039/
- https://support.microsoft.com/en-us/topic/ms10-095-vulnerability-in-microsoft-windows-could-allow-remote-code-execution-a64095ed-cb58-8e45-33ee-84ce0dc52e2e
- https://www.tenable.com/plugins/nessus/84734
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2016/ms16-007
---

# Microsoft Windows DLL远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aNt315qvX_pLhsoQVJ25rybUOUIOS6iQ9uE-DhwEM2HDW_r_rclpVKP0-7v61_w9iNrNMeH1y5noPTRnopq89aChzIMKvji4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Windows
- **收录日期**：2015-07-15
- **PoC 状态**：Not yet public

## 描述

Microsoft Windows是美国微软（Microsoft）公司发布的一系列操作系统。 当Microsoft Windows不正确处理动态链接库DLL文件加载时，存在远程执行代码漏洞。成功利用此漏洞的攻击者可以完全控制受影响的系统。以下版本受到影响：Microsoft Windows 7 SP1，Windows Server 2008 R2 SP1，Windows 8.1，Windows Server 2012 R2，Windows RT 8.1。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://support.microsoft.com/zh-cn/topic/windows-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-2017-%E5%B9%B4-6-%E6%9C%88-13-%E6%97%A5-246e1905-e687-3e7e-24e3-ca51c2cce0a1
- https://www.cnblogs.com/mrhonest/p/10892974.html
- https://zone.ci/aliyun/ali_nvd/186298.html
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2015/ms15-069
- https://www.rapid7.com/db/vulnerabilities/msft-cve-2017-0039/
- https://support.microsoft.com/en-us/topic/ms10-095-vulnerability-in-microsoft-windows-could-allow-remote-code-execution-a64095ed-cb58-8e45-33ee-84ce0dc52e2e
- https://www.tenable.com/plugins/nessus/84734
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2016/ms16-007
