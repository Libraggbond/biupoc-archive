---
title: Microsoft Windows Media Decompression 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: microsoft
product: Windows
published: '2010-06-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vF0l_hRfPuuOLLm8ZDpoB23iXXZ3nUjdRUswhYFu2fgsS8sG3MfpNl4vuV8yNUVI6pLIS9KkcLLXeAPgWuw4MhRqER-rEsQ-amHCbm87YPkz9_-IEf8ftdc
references:
- https://support.microsoft.com/zh-cn/topic/ms15-057-windows-media-player-%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-2015-%E5%B9%B4-6-%E6%9C%88-9-%E6%97%A5-4730c6ad-b4f1-93bd-049f-a5581d18854b
- https://www.h3c.com/cn/d_201103/709853_30003_0.htm
- https://www.hkcert.org/tc/security-bulletin/microsoft-windows-media-format-runtime-remote-code-execution-vulnerability
- https://www.syue.com/News/Bug/8970.html
- https://www.tenable.com/plugins/nessus/46840
- https://www.hkcert.org/security-bulletin/microsoft-windows-media-decompression-vulnerability
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2015/ms15-057
- https://support.microsoft.com/en-us/topic/ms16-027-security-update-for-windows-media-to-address-remote-code-execution-march-8-2016-55b7f0c0-d18e-b46f-3631-32150b399650
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2016/ms16-027
---

# Microsoft Windows Media Decompression 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vF0l_hRfPuuOLLm8ZDpoB23iXXZ3nUjdRUswhYFu2fgsS8sG3MfpNl4vuV8yNUVI6pLIS9KkcLLXeAPgWuw4MhRqER-rEsQ-amHCbm87YPkz9_-IEf8ftdc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Windows
- **收录日期**：2010-06-09
- **PoC 状态**：Not yet public

## 描述

Microsoft Windows 2000、XP、Server 2003、 Vista和Server 2008上运行的DirectShow存在未明漏洞，远程攻击者可利用含有特制压缩数据的媒体文件执行任意代码，即"MJPEG媒体解压缩漏洞"。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://support.microsoft.com/zh-cn/topic/ms15-057-windows-media-player-%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-2015-%E5%B9%B4-6-%E6%9C%88-9-%E6%97%A5-4730c6ad-b4f1-93bd-049f-a5581d18854b
- https://www.h3c.com/cn/d_201103/709853_30003_0.htm
- https://www.hkcert.org/tc/security-bulletin/microsoft-windows-media-format-runtime-remote-code-execution-vulnerability
- https://www.syue.com/News/Bug/8970.html
- https://www.tenable.com/plugins/nessus/46840
- https://www.hkcert.org/security-bulletin/microsoft-windows-media-decompression-vulnerability
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2015/ms15-057
- https://support.microsoft.com/en-us/topic/ms16-027-security-update-for-windows-media-to-address-remote-code-execution-march-8-2016-55b7f0c0-d18e-b46f-3631-32150b399650
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2016/ms16-027
