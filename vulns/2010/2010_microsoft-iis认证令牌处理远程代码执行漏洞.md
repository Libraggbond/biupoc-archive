---
title: Microsoft IIS认证令牌处理远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: microsoft
product: Microsoft IIS
published: '2010-06-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/inzV43c-DbIND8b8B4vDi0_6J9lOiGG4FmVxWridOQM7XOQkLGzZjloFC63OpXDQbUYerP7EsxrmTelyFQzHRpEvba609VfINpobgNeerIBmMA
references:
- https://www.nsfocus.com.cn/upload/contents/2015/05/20150529091410_35603.docx
- https://www.51cto.com/article/472948.html
- http://www.h3c.com/cn/d_201006/677354_30003_0.htm
- https://support.microsoft.com/zh-cn/topic/ms10-065-microsoft-internet-information-services-iis-%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-e8f66a02-c259-37d2-5853-a0f4edae0609
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2010/ms10-040
- https://support.microsoft.com/en-us/topic/ms10-040-vulnerability-in-internet-information-services-could-allow-remote-code-execution-20d0be7f-2134-7a52-16aa-41d237650f9a
---

# Microsoft IIS认证令牌处理远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/inzV43c-DbIND8b8B4vDi0_6J9lOiGG4FmVxWridOQM7XOQkLGzZjloFC63OpXDQbUYerP7EsxrmTelyFQzHRpEvba609VfINpobgNeerIBmMA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Microsoft IIS
- **收录日期**：2010-06-09
- **PoC 状态**：Not yet public

## 描述

Microsoft Internet信息服务(IIS)是Microsoft Windows自带的一个网络信息服务器，其中包含HTTP服务功能。 IIS Web服务器在解析从客户端所接收到了认证信息时没有正确地分配内存，远程攻击者可以通过发送特制的认证报文导致以工作进程标识(WPI)的上下文中执行代码。必须启用了Extended Protection for Authentication功能才可以利用这个漏洞(默认为禁用)。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.nsfocus.com.cn/upload/contents/2015/05/20150529091410_35603.docx
- https://www.51cto.com/article/472948.html
- http://www.h3c.com/cn/d_201006/677354_30003_0.htm
- https://support.microsoft.com/zh-cn/topic/ms10-065-microsoft-internet-information-services-iis-%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-e8f66a02-c259-37d2-5853-a0f4edae0609
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2010/ms10-040
- https://support.microsoft.com/en-us/topic/ms10-040-vulnerability-in-internet-information-services-could-allow-remote-code-execution-20d0be7f-2134-7a52-16aa-41d237650f9a
