---
title: Samsung Security Manager 远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: ''
product: Samsung Security Manager
published: '2015-05-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FPJApVoTrzhtny4hjZaII2ip4_cCzni0cBzFBT7J-_N0I6_WBnHArQk4uX7p6Ls0S-bJcpYK0wq0D_tLJE-SX9Oto8hKuLPiqg1q5Q
references:
- https://www.vulncheck.com/advisories/samsung-security-manager-activemq-file-upload-rce
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=29556
- https://www.nsfocus.net/vulndb/29817
- https://www.rapid7.com/db/modules/exploit/windows/browser/samsung_security_manager_put/
- https://github.com/rapid7/metasploit-framework/blob/master/modules/exploits/windows/browser/samsung_security_manager_put.rb
- https://nvd.nist.gov/vuln/detail/CVE-2016-15046
- https://www.cvedetails.com/product/31100/Samsung-Samsung-Security-Manager.html?vendor_id=822
- https://www.northit.co.uk/cve/2015/3435
---

# Samsung Security Manager 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FPJApVoTrzhtny4hjZaII2ip4_cCzni0cBzFBT7J-_N0I6_WBnHArQk4uX7p6Ls0S-bJcpYK0wq0D_tLJE-SX9Oto8hKuLPiqg1q5Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Samsung Security Manager
- **收录日期**：2015-05-01
- **PoC 状态**：Not yet public

## 描述

Samsung Security Manager（SSM）是韩国三星（Samsung）公司的一套录像设备的中心管理平台，它支持站点群组管理、显示登记的设备列表、通过鼠标拖放或双击操作实现指定视频边框播放等。 SSM 1.31之前版本中存在安全漏洞。远程攻击者可通过发送HTTP PUT或MOVE请求，上传文件利用该漏洞执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.vulncheck.com/advisories/samsung-security-manager-activemq-file-upload-rce
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=29556
- https://www.nsfocus.net/vulndb/29817
- https://www.rapid7.com/db/modules/exploit/windows/browser/samsung_security_manager_put/
- https://github.com/rapid7/metasploit-framework/blob/master/modules/exploits/windows/browser/samsung_security_manager_put.rb
- https://nvd.nist.gov/vuln/detail/CVE-2016-15046
- https://www.cvedetails.com/product/31100/Samsung-Samsung-Security-Manager.html?vendor_id=822
- https://www.northit.co.uk/cve/2015/3435
