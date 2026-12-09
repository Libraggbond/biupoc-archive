---
title: Microsoft Windows DNS Server NAPTR查询远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: microsoft
product: Windows
published: '2011-08-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/rAnwJc2Rc0NZgP48X1QOLQw6ChZIDJ1NsfymGJu8vqmjc-PUHRfDiVnZ4_Q6N7YTKpjus6kMoQOQ4qMVT3Jj8Vx59kvvQWLuwdTA8ZQxjOjauNvt2cE9uC2VMg
references:
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2011/ms11-058
- https://cve.imfht.com/detail/CVE-2011-1966
- https://www.cnblogs.com/mrhonest/p/10892286.html
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2011/ms11-058
- https://www.h3c.com/cn/d_201109/724264_30003_0.htm
- https://www.hkcert.org/security-bulletin/microsoft-windows-dns-server-multiple-vulnerabilities
---

# Microsoft Windows DNS Server NAPTR查询远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rAnwJc2Rc0NZgP48X1QOLQw6ChZIDJ1NsfymGJu8vqmjc-PUHRfDiVnZ4_Q6N7YTKpjus6kMoQOQ4qMVT3Jj8Vx59kvvQWLuwdTA8ZQxjOjauNvt2cE9uC2VMg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Windows
- **收录日期**：2011-08-11
- **PoC 状态**：Not yet public

## 描述

Windows DNS Server是微软公司推出的域名系统或者域名服务，域名系统为Internet上的主机分配域名地址和IP地址。 Windows DNS Server在NAPTR查询的实现上存在远程代码执行漏洞，由于在处理不存在域的查询时存在错误，可造成服务器停止响应。远程攻击者可利用此漏洞以系统级别的权限执行任意代码，完全控制受影响计算机。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2011/ms11-058
- https://cve.imfht.com/detail/CVE-2011-1966
- https://www.cnblogs.com/mrhonest/p/10892286.html
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2011/ms11-058
- https://www.h3c.com/cn/d_201109/724264_30003_0.htm
- https://www.hkcert.org/security-bulletin/microsoft-windows-dns-server-multiple-vulnerabilities
