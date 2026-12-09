---
title: Nacos /v1/cs/configs 信息泄露漏洞
cve: ''
severity: 高危
type: 信息泄露
vendor: alibaba
product: Nacos
published: '2024-10-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1-DbzheBYph_ZywVYRJE5KquWvA5PuI24Ao66B9PQxOcfnXc4lUqWLxEBnFbQEloj3iunN91vFUsAsbweFYheNXJ
references:
- https://developer.aliyun.com/ask/668603
- https://whoopscs.com/posts/nacos-vuln-list/
- https://www.gksec.com/nacos_unauthorized.html
- https://cloud.tencent.com/developer/article/2517004
- https://nacos.io/zh-cn/docs/open-api.html
- https://www.aliyun.com/sswb/1238868.html
- https://github.com/alibaba/nacos/issues/14040
- https://github.com/alibaba/nacos/issues/12221
- https://vi.strobes.co/cve/CVE-2021-29441
- https://www.exploit-db.com/exploits/51205
---

# Nacos /v1/cs/configs 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1-DbzheBYph_ZywVYRJE5KquWvA5PuI24Ao66B9PQxOcfnXc4lUqWLxEBnFbQEloj3iunN91vFUsAsbweFYheNXJ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄露
- **影响产品**：Nacos
- **收录日期**：2024-10-18
- **PoC 状态**：Not yet public

## 描述

Nacos是一个更易于构建云原生应用的动态服务发现、配置管理和服务管理平台。Nacos存在未授权文件下载，攻击者在不登录情况下可未授权下载系统配置文件。 &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://developer.aliyun.com/ask/668603
- https://whoopscs.com/posts/nacos-vuln-list/
- https://www.gksec.com/nacos_unauthorized.html
- https://cloud.tencent.com/developer/article/2517004
- https://nacos.io/zh-cn/docs/open-api.html
- https://www.aliyun.com/sswb/1238868.html
- https://github.com/alibaba/nacos/issues/14040
- https://github.com/alibaba/nacos/issues/12221
- https://vi.strobes.co/cve/CVE-2021-29441
- https://www.exploit-db.com/exploits/51205
