---
title: Microsoft Video Control 远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: microsoft
product: Microsoft Video Control
published: '2016-10-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Vr39GnVkbO9DwzVr45-SWZz5eiRVxK-OicMe49NT03eS09x0flKt0kaBr1GDqTGx1dxK_uAf6R8mq8cVgYaWz2NN6Xdq13kz40FI
references:
- https://support.microsoft.com/zh-cn/topic/ms16-131-microsoft-video-control-%E5%AE%89%E5%85%A8%E6%9B%B4%E6%96%B0-2016-%E5%B9%B4-11-%E6%9C%88-8-%E6%97%A5-96eb2bc7-3296-a321-2696-4a43333f2674
- https://support.microsoft.com/zh-cn/topic/ms16-122-microsoft-video-control-%E5%AE%89%E5%85%A8%E6%9B%B4%E6%96%B0-2016-%E5%B9%B4-10-%E6%9C%88-11-%E6%97%A5-fd744f85-391a-2016-de79-03a32916b249
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2016/ms16-131
- https://nvd.nist.gov/vuln/detail/CVE-2016-0142
- https://www.cve.org/CVERecord?id=CVE-2016-7248
- https://support.microsoft.com/en-us/topic/ms16-122-security-update-for-microsoft-video-control-october-11-2016-fd744f85-391a-2016-de79-03a32916b249
- https://www.tenablecloud.cn/plugins/nessus/94632
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2009/ms09-032
---

# Microsoft Video Control 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Vr39GnVkbO9DwzVr45-SWZz5eiRVxK-OicMe49NT03eS09x0flKt0kaBr1GDqTGx1dxK_uAf6R8mq8cVgYaWz2NN6Xdq13kz40FI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Microsoft Video Control
- **收录日期**：2016-10-14
- **PoC 状态**：Not yet public

## 描述

Microsoft Windows是美国微软（Microsoft）公司发布的一系列操作系统。Video Control是其中的一个视频控制器组件。 Microsoft Windows中的Video Control存在远程代码执行漏洞。远程攻击者可借助特制的网页利用该漏洞在当前用户上下文中执行任意代码。以下产品和版本受到影响：Microsoft Windows Vista，Windows 7，Windows 8.1，Windows RT 8.1，Windows 10 Gold，1511，1607。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://support.microsoft.com/zh-cn/topic/ms16-131-microsoft-video-control-%E5%AE%89%E5%85%A8%E6%9B%B4%E6%96%B0-2016-%E5%B9%B4-11-%E6%9C%88-8-%E6%97%A5-96eb2bc7-3296-a321-2696-4a43333f2674
- https://support.microsoft.com/zh-cn/topic/ms16-122-microsoft-video-control-%E5%AE%89%E5%85%A8%E6%9B%B4%E6%96%B0-2016-%E5%B9%B4-10-%E6%9C%88-11-%E6%97%A5-fd744f85-391a-2016-de79-03a32916b249
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2016/ms16-131
- https://nvd.nist.gov/vuln/detail/CVE-2016-0142
- https://www.cve.org/CVERecord?id=CVE-2016-7248
- https://support.microsoft.com/en-us/topic/ms16-122-security-update-for-microsoft-video-control-october-11-2016-fd744f85-391a-2016-de79-03a32916b249
- https://www.tenablecloud.cn/plugins/nessus/94632
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2009/ms09-032
