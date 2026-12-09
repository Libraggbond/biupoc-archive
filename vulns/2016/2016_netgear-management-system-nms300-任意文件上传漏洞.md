---
title: Netgear Management System NMS300 任意文件上传漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: netgear
product: Netgear Management System
published: '2016-02-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/AednEPbjY6caFS7H_0CEkLRL--Gj4kgeQlVujL729KKT6NR6wWacWAj7Hyiwaqq8rMXURl5sUbqedB1GvYpIA8A8k00MzADfWfE5XjsSZ3MmWsfC
references:
- https://www.kb.cert.org/vuls/id/777024
- https://www.anquanke.com/post/id/83458
- https://nvd.nist.gov/vuln/detail/CVE-2016-1524
- https://www.exploit-db.com/exploits/39515
- https://kb.netgear.com/000038847/Security-Advisory-for-Path-Traversal-and-Command-Execution-in-NMS300-Network-Management-System-PSV-2016-0055
- https://www.sonicwall.com/blog/netgear-prosafe-nms-mfileuploadcontroller-vulnerability
- https://github.com/pedrib/PoC/blob/master/advisories/netgear_nms_rce.txt
- https://nvd.nist.gov/vuln/detail/CVE-2024-5247
- https://www1.szu.edu.cn/nc/view.asp?id=351
- https://www.rapid7.com/db/modules/exploit/windows/http/netgear_nms_rce/
---

# Netgear Management System NMS300 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AednEPbjY6caFS7H_0CEkLRL--Gj4kgeQlVujL729KKT6NR6wWacWAj7Hyiwaqq8rMXURl5sUbqedB1GvYpIA8A8k00MzADfWfE5XjsSZ3MmWsfC) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Netgear Management System
- **收录日期**：2016-02-13
- **PoC 状态**：Not yet public

## 描述

Netgear Management System NMS300是美国网件（NetGear）公司的一套用于诊断、控制和优化网络设备的网络管理系统。 Netgear Management System NMS300 1.5.0.11及之前版本中存在任意文件上传漏洞。远程攻击者可通过使用fileUpload.do或lib-1.0/external/flash/fileUpload.do文件上传JSP文件，并发送直接的请求访问该文件利用该漏洞执行任意Java代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.kb.cert.org/vuls/id/777024
- https://www.anquanke.com/post/id/83458
- https://nvd.nist.gov/vuln/detail/CVE-2016-1524
- https://www.exploit-db.com/exploits/39515
- https://kb.netgear.com/000038847/Security-Advisory-for-Path-Traversal-and-Command-Execution-in-NMS300-Network-Management-System-PSV-2016-0055
- https://www.sonicwall.com/blog/netgear-prosafe-nms-mfileuploadcontroller-vulnerability
- https://github.com/pedrib/PoC/blob/master/advisories/netgear_nms_rce.txt
- https://nvd.nist.gov/vuln/detail/CVE-2024-5247
- https://www1.szu.edu.cn/nc/view.asp?id=351
- https://www.rapid7.com/db/modules/exploit/windows/http/netgear_nms_rce/
