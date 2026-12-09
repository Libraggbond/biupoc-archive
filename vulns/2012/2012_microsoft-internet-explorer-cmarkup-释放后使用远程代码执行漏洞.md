---
title: Microsoft Internet Explorer CMarkup 释放后使用远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: microsoft
product: Microsoft Internet Explorer
published: '2012-12-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xO5BXuS6DEomIGXkha-PWJrUDLNT6ZqRjRX1APAk2lYiVkudxs2Ne_FbM8XL6iJ34vq3Q4YHir2argwlIHcsbUJQfve-hBNQholKubmPCDd9iwv5nGreCjNwqIJGA0vEQArjRtaM
references:
- https://www.kb.cert.org/vuls/id/222929
- https://nvd.nist.gov/vuln/detail/CVE-2013-0020
- https://www.zerodayinitiative.com/advisories/zdi-14-140/
- https://www.hkcert.org/security-bulletin/microsoft-internet-explorer-8-cmarkup-use-after-free-vulnerability
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2013/ms13-009
- https://www.kb.cert.org/vuls/id/732479
- https://www.nccgroup.com/research/microsoft-internet-explorer-cmarkup-use-after-free/
- https://www.exploit-db.com/exploits/32851
- https://nvd.nist.gov/vuln/detail/CVE-2014-1770
- https://cve.imfht.com/detail/CVE-2012-4782
- https://www.hkcert.org/tc/security-bulletin/microsoft-internet-explorer-8-cmarkup-use-after-free-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2013-3143
---

# Microsoft Internet Explorer CMarkup 释放后使用远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xO5BXuS6DEomIGXkha-PWJrUDLNT6ZqRjRX1APAk2lYiVkudxs2Ne_FbM8XL6iJ34vq3Q4YHir2argwlIHcsbUJQfve-hBNQholKubmPCDd9iwv5nGreCjNwqIJGA0vEQArjRtaM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Microsoft Internet Explorer
- **收录日期**：2012-12-12
- **PoC 状态**：Not yet public

## 描述

Microsoft Internet Explorer是美国微软（Microsoft）公司发布的Windows操作系统中默认捆绑的Web浏览器。 Microsoft Internet Explorer 9和10版本中存在释放后使用漏洞。通过特制的网站触发对已删除的对象的访问，远程攻击者利用该漏洞执行任意代码，又名‘Cmarkup释放后使用漏洞漏洞’。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.kb.cert.org/vuls/id/222929
- https://nvd.nist.gov/vuln/detail/CVE-2013-0020
- https://www.zerodayinitiative.com/advisories/zdi-14-140/
- https://www.hkcert.org/security-bulletin/microsoft-internet-explorer-8-cmarkup-use-after-free-vulnerability
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2013/ms13-009
- https://www.kb.cert.org/vuls/id/732479
- https://www.nccgroup.com/research/microsoft-internet-explorer-cmarkup-use-after-free/
- https://www.exploit-db.com/exploits/32851
- https://nvd.nist.gov/vuln/detail/CVE-2014-1770
- https://cve.imfht.com/detail/CVE-2012-4782
- https://www.hkcert.org/tc/security-bulletin/microsoft-internet-explorer-8-cmarkup-use-after-free-vulnerability
- https://nvd.nist.gov/vuln/detail/CVE-2013-3143
