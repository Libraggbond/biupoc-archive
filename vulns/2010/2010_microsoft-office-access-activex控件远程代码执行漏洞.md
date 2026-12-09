---
title: Microsoft Office Access ActiveX控件远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: microsoft
product: Microsoft Office Access
published: '2010-07-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/T2eQpHpUT37abKjjOwBmdYu8nmiicxKDvtFVu_CTBTDGExJic0H1jtsqIFwdIxRz0HwBWk0babQ_oYncA4rzqbVCv04BGSXOYk9EX9AtP4PzsnISogc
references:
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2010/ms10-044
- https://www.tenable.com/plugins/nessus/47712
- https://bbs.kanxue.com/thread-116781.htm
- https://www.h3c.com/cn/d_201007/683282_30003_0.htm
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2008/ms08-041
- https://www.cvedetails.com/cve/CVE-2010-0814/
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2009/ms09-043
- https://www.hkcert.org/security-bulletin/microsoft-office-access-activex-controls-multiple-vulnerabilities-14-july-2010
- https://support.microsoft.com/zh-cn/topic/ms16-004-%E7%94%A8%E4%BA%8E%E4%BF%AE%E5%A4%8D%E8%BF%9C%E7%A8%8B%E6%89%A7%E8%A1%8C%E4%BB%A3%E7%A0%81%E6%BC%8F%E6%B4%9E%E7%9A%84-microsoft-office-%E5%AE%89%E5%85%A8%E6%9B%B4%E6%96%B0%E7%A8%8B%E5%BA%8F-2016-%E5%B9%B4-1-%E6%9C%88-12-%E6%97%A5-6888f11f-94c7-27e6-3185-e8dae3d43dc1
---

# Microsoft Office Access ActiveX控件远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/T2eQpHpUT37abKjjOwBmdYu8nmiicxKDvtFVu_CTBTDGExJic0H1jtsqIFwdIxRz0HwBWk0babQ_oYncA4rzqbVCv04BGSXOYk9EX9AtP4PzsnISogc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Microsoft Office Access
- **收录日期**：2010-07-15
- **PoC 状态**：Not yet public

## 描述

Microsoft Access是美国微软（Microsoft）公司Office套件中的一套关系数据库管理系统。 Microsoft Office Access 2003 SP3 以及2007 SP1和SP2在以特定的顺序实例化ACCWIZ.dll库所提供的ImexGrid和FieldList等ActiveX控件时，执行流可能会进入到未分配的内存区域，导致以当前用户的权限执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2010/ms10-044
- https://www.tenable.com/plugins/nessus/47712
- https://bbs.kanxue.com/thread-116781.htm
- https://www.h3c.com/cn/d_201007/683282_30003_0.htm
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2008/ms08-041
- https://www.cvedetails.com/cve/CVE-2010-0814/
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2009/ms09-043
- https://www.hkcert.org/security-bulletin/microsoft-office-access-activex-controls-multiple-vulnerabilities-14-july-2010
- https://support.microsoft.com/zh-cn/topic/ms16-004-%E7%94%A8%E4%BA%8E%E4%BF%AE%E5%A4%8D%E8%BF%9C%E7%A8%8B%E6%89%A7%E8%A1%8C%E4%BB%A3%E7%A0%81%E6%BC%8F%E6%B4%9E%E7%9A%84-microsoft-office-%E5%AE%89%E5%85%A8%E6%9B%B4%E6%96%B0%E7%A8%8B%E5%BA%8F-2016-%E5%B9%B4-1-%E6%9C%88-12-%E6%97%A5-6888f11f-94c7-27e6-3185-e8dae3d43dc1
