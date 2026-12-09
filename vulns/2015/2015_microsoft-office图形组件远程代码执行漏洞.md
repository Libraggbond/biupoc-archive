---
title: Microsoft Office图形组件远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: microsoft
product: Microsoft Office
published: '2015-08-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RQixNHkQNS56PigtKuvRYzvPYqXXK1QPRBZjIH7oAZIcchrpzCUMNpxZjgPzY2IH2U-rg6Zzr-W1G8t4kxmt5IxXOUZU3DVVsIfCFbLzUw
references:
- https://support.microsoft.com/zh-cn/topic/microsoft-%E5%AE%89%E5%85%A8%E5%85%AC%E5%91%8A-microsoft-%E5%9B%BE%E5%BD%A2%E7%BB%84%E4%BB%B6%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-8b3e2c34-2b56-f505-ea71-7747b3f55262
- https://cloud.tencent.com/developer/article/2592966
- https://support.microsoft.com/zh-cn/topic/ms15-035-microsoft-%E5%9B%BE%E5%BD%A2%E7%BB%84%E4%BB%B6%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E6%89%A7%E8%A1%8C%E4%BB%A3%E7%A0%81-2015-%E5%B9%B4-4-%E6%9C%88-14-%E6%97%A5-6d647d15-897e-4998-af17-278f2cb8d6f8
- https://www.anquanke.com/post/id/313312
- https://support.microsoft.com/en-us/topic/microsoft-security-advisory-vulnerability-in-microsoft-graphics-component-could-allow-remote-code-execution-8b3e2c34-2b56-f505-ea71-7747b3f55262
- https://support.microsoft.com/en-us/topic/ms15-035-vulnerability-in-microsoft-graphics-component-could-allow-remote-code-execution-april-14-2015-6d647d15-897e-4998-af17-278f2cb8d6f8
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2015/ms15-080
---

# Microsoft Office图形组件远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RQixNHkQNS56PigtKuvRYzvPYqXXK1QPRBZjIH7oAZIcchrpzCUMNpxZjgPzY2IH2U-rg6Zzr-W1G8t4kxmt5IxXOUZU3DVVsIfCFbLzUw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Microsoft Office
- **收录日期**：2015-08-15
- **PoC 状态**：Not yet public

## 描述

Microsoft Office是美国微软（Microsoft）公司开发的一款办公软件套件产品。常用组件有Word、Excel、Access、Powerpoint、FrontPage等。 当Microsoft Office无法正确处理Office图形库(OGL)字体时存在远程代码执行漏洞。成功利用此漏洞的攻击者可以完全控制受影响的系统。以下版本受到影响：Microsoft Office 2007 SP3和2010 SP2，Live Meeting 2007 Console，Lync 2010，Lync 2010 Attendee，Lync 2013 SP1，Lync Basic 2013 SP1。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://support.microsoft.com/zh-cn/topic/microsoft-%E5%AE%89%E5%85%A8%E5%85%AC%E5%91%8A-microsoft-%E5%9B%BE%E5%BD%A2%E7%BB%84%E4%BB%B6%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C-8b3e2c34-2b56-f505-ea71-7747b3f55262
- https://cloud.tencent.com/developer/article/2592966
- https://support.microsoft.com/zh-cn/topic/ms15-035-microsoft-%E5%9B%BE%E5%BD%A2%E7%BB%84%E4%BB%B6%E4%B8%AD%E7%9A%84%E6%BC%8F%E6%B4%9E%E5%8F%AF%E8%83%BD%E5%85%81%E8%AE%B8%E8%BF%9C%E7%A8%8B%E6%89%A7%E8%A1%8C%E4%BB%A3%E7%A0%81-2015-%E5%B9%B4-4-%E6%9C%88-14-%E6%97%A5-6d647d15-897e-4998-af17-278f2cb8d6f8
- https://www.anquanke.com/post/id/313312
- https://support.microsoft.com/en-us/topic/microsoft-security-advisory-vulnerability-in-microsoft-graphics-component-could-allow-remote-code-execution-8b3e2c34-2b56-f505-ea71-7747b3f55262
- https://support.microsoft.com/en-us/topic/ms15-035-vulnerability-in-microsoft-graphics-component-could-allow-remote-code-execution-april-14-2015-6d647d15-897e-4998-af17-278f2cb8d6f8
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2015/ms15-080
