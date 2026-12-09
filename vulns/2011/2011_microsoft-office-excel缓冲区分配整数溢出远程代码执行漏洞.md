---
title: Microsoft Office Excel缓冲区分配整数溢出远程代码执行漏洞
cve: ''
severity: 严重
type: 整数溢出
vendor: microsoft
product: Microsoft Office Excel
published: '2011-04-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DcZ99iURfg67yEEeSvDPqdzjYcpTFkEQ389fyYbC-yTGQMaKXuupShK0kBpZuWOBAqhtF5_x6gLAutnB0n8bTAZuPW9-mzuVRY68wtsn4jB71a5XaYrQGSijIGIZSt3aDLgH0Q
references:
- https://www.nsfocus.net/vulndb/16685
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2011/ms11-021
- https://www.cnblogs.com/Ox9A82/p/5713482.html
- https://avd.aliyun.com/detail?id=AVD-2011-0103
- http://cve.scap.org.cn/vulnerabilities/vendor/microsoft?page=554
- https://cve.imfht.com/detail/CVE-2011-1235?lang=en
- https://www.exploit-db.com/exploits/35573
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2008/ms08-057
- https://nvd.nist.gov/vuln/detail/cve-2009-0561
- https://www.cve.org/CVERecord?id=CVE-2026-40362
---

# Microsoft Office Excel缓冲区分配整数溢出远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DcZ99iURfg67yEEeSvDPqdzjYcpTFkEQ389fyYbC-yTGQMaKXuupShK0kBpZuWOBAqhtF5_x6gLAutnB0n8bTAZuPW9-mzuVRY68wtsn4jB71a5XaYrQGSijIGIZSt3aDLgH0Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：整数溢出
- **影响产品**：Microsoft Office Excel
- **收录日期**：2011-04-14
- **PoC 状态**：Not yet public

## 描述

Microsoft Excel是美国微软（Microsoft）公司Office套件中的一款电子表格处理软件。 Microsoft Excel中存在缓冲区分配整数溢出远程代码执行漏洞，远程攻击者可利用此漏洞以当前用户权限执行任意代码或造成拒绝服务。Microsoft Office Excel处理特制Excel文件的方式中存在一个远程执行代码漏洞。成功利用此漏洞的攻击者便可完全控制受影响的系统。攻击者可随后安装程序；查看、更改或删除数据；或者创建拥有完全用户权限的新帐户。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.nsfocus.net/vulndb/16685
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2011/ms11-021
- https://www.cnblogs.com/Ox9A82/p/5713482.html
- https://avd.aliyun.com/detail?id=AVD-2011-0103
- http://cve.scap.org.cn/vulnerabilities/vendor/microsoft?page=554
- https://cve.imfht.com/detail/CVE-2011-1235?lang=en
- https://www.exploit-db.com/exploits/35573
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2008/ms08-057
- https://nvd.nist.gov/vuln/detail/cve-2009-0561
- https://www.cve.org/CVERecord?id=CVE-2026-40362
