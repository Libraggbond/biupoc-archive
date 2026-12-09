---
title: Microsoft Office COM对象验证远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: microsoft
product: Microsoft Office
published: '2010-06-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/v8UYuL2-R2A5Lx9KcBYX32t0L51e35LieGxYHQfJGBQXwVxo66KG-BeMwtYOhMYgiNtn2FqCI4k5M2A6QWPVrpBE5xPhfvlCO1RfMexs1jZ3bY4
references:
- https://www.yisu.com/cve/5041.html
- https://cve.imfht.com/detail/CVE-2010-1263
- https://support.microsoft.com/zh-cn/topic/microsoft-office-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-2017-%E5%B9%B4-5-%E6%9C%88-9-%E6%97%A5-b8e28ef9-f862-3538-8c94-09267b6c6089
- https://support.microsoft.com/en-us/topic/ms10-087-vulnerabilities-in-microsoft-office-could-allow-remote-code-execution-8b6de553-32fc-c6b8-c2b9-cae72fb6703e
- https://cve.imfht.com/detail/CVE-2010-1263?lang=en
---

# Microsoft Office COM对象验证远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/v8UYuL2-R2A5Lx9KcBYX32t0L51e35LieGxYHQfJGBQXwVxo66KG-BeMwtYOhMYgiNtn2FqCI4k5M2A6QWPVrpBE5xPhfvlCO1RfMexs1jZ3bY4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Microsoft Office
- **收录日期**：2010-06-09
- **PoC 状态**：Not yet public

## 描述

Microsoft Office是美国微软（Microsoft）公司开发的一款办公软件套件产品。常用组件有Word、Excel、Access、Powerpoint、FrontPage等。 Microsoft Office的Windows Shell和WordPad在实例化过程中不能正确验证COM对象。远程攻击者可借助特制文件执行任意代码。 该漏洞位于以下版本中：Microsoft Windows XP SP2和SP3版本，Windows Server 2003 SP2版本，Windows Vista SP1和SP2版本，Windows Server 2008 Gold、SP2、R2版本，Windows 7版本，Microsoft Office XP SP3版本，Office 2003 SP3版本，Office System 2007 SP1和SP2版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.yisu.com/cve/5041.html
- https://cve.imfht.com/detail/CVE-2010-1263
- https://support.microsoft.com/zh-cn/topic/microsoft-office-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-2017-%E5%B9%B4-5-%E6%9C%88-9-%E6%97%A5-b8e28ef9-f862-3538-8c94-09267b6c6089
- https://support.microsoft.com/en-us/topic/ms10-087-vulnerabilities-in-microsoft-office-could-allow-remote-code-execution-8b6de553-32fc-c6b8-c2b9-cae72fb6703e
- https://cve.imfht.com/detail/CVE-2010-1263?lang=en
