---
title: EnGenius /web/cgi-bin/usbinteract.cgi 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行,两高一弱2025
vendor: ''
product: EnGenius
published: '2025-08-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yn2CBKET_RIFGQK64I_uBRgcnzc5LvLXN3jWTHg6HWeKbWo7jOsH8ynb5bgS9TLpwVcQMJJtdwaHplay0VyzBXGxHmqvegvn-eTLjhdFjA
references:
- https://www.gm7.org/archives/53349
- https://www.hzon.com/articles/84323037171571713.html
- https://www.exploit-db.com/exploits/42114
- https://cn-sec.com/archives/3997314.html
- https://cn-sec.com/archives/3994398.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-34035
- https://vulncheck.com/advisories/engenius-enshare-iot-gigabit-cloud-service
- https://github.com/projectdiscovery/nuclei-templates/issues/12920
- https://avd.aliyun.com/detail?id=AVD-2025-34035
- https://unit42.paloaltonetworks.com/unit42-multi-exploit-iotlinux-botnets-mirai-gafgyt-target-apache-struts-sonicwall/
---

# EnGenius /web/cgi-bin/usbinteract.cgi 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yn2CBKET_RIFGQK64I_uBRgcnzc5LvLXN3jWTHg6HWeKbWo7jOsH8ynb5bgS9TLpwVcQMJJtdwaHplay0VyzBXGxHmqvegvn-eTLjhdFjA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行,两高一弱2025
- **影响产品**：EnGenius
- **收录日期**：2025-08-29
- **PoC 状态**：Not yet public

## 描述

EnGenius usbinteract.cgi接口处存在远程命令执行漏洞，未经身份验证的远程攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个 web 服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.gm7.org/archives/53349
- https://www.hzon.com/articles/84323037171571713.html
- https://www.exploit-db.com/exploits/42114
- https://cn-sec.com/archives/3997314.html
- https://cn-sec.com/archives/3994398.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-34035
- https://vulncheck.com/advisories/engenius-enshare-iot-gigabit-cloud-service
- https://github.com/projectdiscovery/nuclei-templates/issues/12920
- https://avd.aliyun.com/detail?id=AVD-2025-34035
- https://unit42.paloaltonetworks.com/unit42-multi-exploit-iotlinux-botnets-mirai-gafgyt-target-apache-struts-sonicwall/
