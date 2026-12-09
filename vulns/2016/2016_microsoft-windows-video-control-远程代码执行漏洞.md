---
title: Microsoft Windows Video Control 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: microsoft
product: Windows
published: '2016-11-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SaxmDxpL_d_bFA_HN9KrL5sdxr0yekPTUeuFtc1AXLHT6NGT85m_GPJ6G_5hRyTvyhES06iCvqU7QgyqfaVyiNKsGM0epZrXq3bN5iyucmy9yGo
references:
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2016/ms16-131
- https://www.h3c.com/cn/d_201612/962435_30003_0.htm
- https://www.tenablecloud.cn/plugins/nessus/94632
- https://zone.ci/aliyun/ali_nvd/159823.html
- https://cve.imfht.com/detail/CVE-2016-7248
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2016/ms16-131
- https://www.tenablecloud.cn/plugins/nessus/94014
- https://zone.ci/aliyun/ali_nvd/159271.html
- https://cve.circl.lu/vuln/cnvd-2016-08940
---

# Microsoft Windows Video Control 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SaxmDxpL_d_bFA_HN9KrL5sdxr0yekPTUeuFtc1AXLHT6NGT85m_GPJ6G_5hRyTvyhES06iCvqU7QgyqfaVyiNKsGM0epZrXq3bN5iyucmy9yGo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Windows
- **收录日期**：2016-11-10
- **PoC 状态**：Not yet public

## 描述

Microsoft Windows是美国微软（Microsoft）公司发布的一系列操作系统。Microsoft Windows Video Control是其中的一个视频控制组件。 Microsoft Windows Video Control中存在远程代码执行漏洞，该漏洞源于程序没有正确处理内存中的对象。攻击者可借助特制的应用程序利用该漏洞在当前用户的上下文中执行任意代码。以下版本受到影响：Microsoft Video Control in Microsoft Windows Vista SP2，Windows 7 SP1，Windows 8.1，Windows RT 8.1，Windows 10 Gold，1511，1607。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2016/ms16-131
- https://www.h3c.com/cn/d_201612/962435_30003_0.htm
- https://www.tenablecloud.cn/plugins/nessus/94632
- https://zone.ci/aliyun/ali_nvd/159823.html
- https://cve.imfht.com/detail/CVE-2016-7248
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2016/ms16-131
- https://www.tenablecloud.cn/plugins/nessus/94014
- https://zone.ci/aliyun/ali_nvd/159271.html
- https://cve.circl.lu/vuln/cnvd-2016-08940
