---
title: Openfire URI 路径存在任意文件读取漏洞
cve: ''
severity: 中危
type: 文件读取
vendor: igniterealtime
product: Openfire
published: '2023-03-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nLHieCoy-3MLKsEYRhDUQAl_GYFRSebXpQQUJ3QJyJfHcGXbQmJRba9SohrCvpAk7COnew01-zdQ-a9LaxQzyQct2OMETFU279X3PA
references:
- https://stack.chaitin.com/vuldb/detail/b9fb8ee7-d95f-4fb2-8c26-07e53e615c3f
- https://www.wangsu.com/news/content/blog/3614
- https://cloud.tencent.com/developer/article/2331229
- https://qkl.seebug.org/vuldb/ssvid-98329
- https://threatprotect.qualys.com/2020/08/24/multiple-vulnerabilities-in-openfire-admin-console/
- https://swarm.ptsecurity.com/openfire-admin-console/
- https://qkl.seebug.org/vuldb/ssvid-99695
- https://nvd.nist.gov/vuln/detail/cve-2023-32315
- https://app.opencve.io/cve/?vendor=igniterealtime
---

# Openfire URI 路径存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nLHieCoy-3MLKsEYRhDUQAl_GYFRSebXpQQUJ3QJyJfHcGXbQmJRba9SohrCvpAk7COnew01-zdQ-a9LaxQzyQct2OMETFU279X3PA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：文件读取
- **影响产品**：Openfire
- **收录日期**：2023-03-13
- **PoC 状态**：Not yet public

## 描述

openfire是免费的、开源的、基于可拓展通讯和表示协议(XMPP)、采用Java编程语言开发的实时协作服务器。Openfire管理控制的PluginServlet.java文件中存在任意文件读取漏洞，此漏洞会导致泄露源码、数据库配置文件等等，导致网站处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/b9fb8ee7-d95f-4fb2-8c26-07e53e615c3f
- https://www.wangsu.com/news/content/blog/3614
- https://cloud.tencent.com/developer/article/2331229
- https://qkl.seebug.org/vuldb/ssvid-98329
- https://threatprotect.qualys.com/2020/08/24/multiple-vulnerabilities-in-openfire-admin-console/
- https://swarm.ptsecurity.com/openfire-admin-console/
- https://qkl.seebug.org/vuldb/ssvid-99695
- https://nvd.nist.gov/vuln/detail/cve-2023-32315
- https://app.opencve.io/cve/?vendor=igniterealtime
